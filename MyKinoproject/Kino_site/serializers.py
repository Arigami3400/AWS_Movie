from .models import *
from rest_framework import serializers



class UserprofileSerializers(serializers.ModelSerializer):
     class Meta:
        model = Userprofile
        fields = '__all__'

class UserprofileRatingSerializers(serializers.ModelSerializer):
     class Meta:
        model = Userprofile
        fields = ['first_name']


class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']



class CountrySerializers(serializers.ModelSerializer):
        class Meta:
            model = Country
            fields = ['country_name']

class DirectorSerializers(serializers.ModelSerializer):
        class Meta:
            model = Director
            fields = ['director_name']


class DirectorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'director_name']

class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']

class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'actor_name']

class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model =Genre
        fields = ['genre_name']



class GenreListSerializers(serializers.ModelSerializer):
    class Meta:
        model =Genre
        fields = ['id', 'genre_name']



class MovieLanguageSerializers(serializers.ModelSerializer):
   class Meta:
       model = MovieLanguage
       fields = ['language', 'video']






class RatingSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    user = UserprofileSerializers()
    class Meta:
        model = Rating
        fields = ['user','parent', 'text', 'created_date', 'stars']

class MomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']

class MovieListSerializers(serializers.ModelSerializer):
    year = serializers.DateField('%Y')
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    class Meta:
        model = MovieLanguage
        fields = ['id', 'movie_image', 'movie_name',
                  'year', 'country', 'genre']

class MovieDetailSerializers(serializers.ModelSerializer):
    year = serializers.DateField('%d-%m-%Y')
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    director = DirectorSerializers(many=True)
    actor = ActorSerializers(many=True)
    movie_languages = MovieLanguageSerializers(many=True, read_only=True)
    ratings = RatingSerializers(many=True, read_only= True)
    moments = MomentsSerializers(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()
    class Meta:
        model = MovieLanguage
        fields = ['id', 'movie_image', 'movie_name',
                  'year', 'country', 'genre', 'director', 'actor', 'types', 'movie_time', 'description','movie_trailer',
                  'movie_status','movie_languages','moments', 'ratings', 'get_avg_rating','get_count_people']


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

class ActorDetailSerializers(serializers.ModelSerializer):
    actor_movie = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'bio', 'actor_image', 'age', 'actor_movie']

    class CountryDetailSerializers(serializers.ModelSerializer):
        country_movie = MovieListSerializers(many=True)

        class Meta:
            model = Country
            fields = ['country_name']


class DirectorDetailSerializers(serializers.ModelSerializer):
    director_movie = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model = Director
        fields = ['id', 'director_name', 'director_image', 'age', 'bio', 'director_movie']

class GenreDetailSerializers(serializers.ModelSerializer):
    genre_movie = MovieListSerializers(many=True, read_only=True)
    class Meta:
        model =Genre
        fields = ['genre_name',]


class CountryDetailSerializers(serializers.ModelSerializer):
      country_movie = MovieListSerializers(many=True)


      class Meta:
          model = Country
          fields = ['country_name']









class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteMovieSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'


class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'