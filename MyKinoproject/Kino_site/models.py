from django.db import models
from django.contrib.auth.models import AbstractUser
from django .core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

STATUS_CHOICES = (
     ('pro', 'pro'),
     ('simple', 'simple'),


)

class Userprofile(AbstractUser):
    age = models.PositiveSmallIntegerField(null=True, blank=True, validators=[MinValueValidator(15),
                                                       MaxValueValidator(80)])
    phone_number = PhoneNumberField(unique=True, null=True, blank=True)
    status = models.CharField(choices=STATUS_CHOICES, default='simple')
    Avatar = models.ImageField( null=True, blank=True, upload_to='avatar/')
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class  Country(models.Model):
    country_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.country_name

class Director(models.Model):
    director_name = models.CharField(max_length=64)
    bio = models.TextField()
    age = models.DateField()
    director_image = models.ImageField(upload_to='director_image/')

    def __str__(self):
        return self.director_name

class Actor(models.Model):
    actor_name = models.CharField(max_length=64)
    bio = models.TextField()
    age = models.DateField()
    actor_image = models.ImageField(upload_to='Actor_image/')

    def __str__(self):
        return self.actor_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.genre_name

class Movie(models.Model):
    movie_name = models.CharField(max_length=64)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name='country_movie')
    director = models.ManyToManyField(Director, related_name='director_movie')
    actor = models.ManyToManyField(Actor, related_name='actor_movie')
    genre = models.ManyToManyField(Genre, related_name='genre_movie')
    TYPES_CHOICES = (
    ('144', '144'),
    ('360', '360'),
    ('480', '480'),
    ('720', '720'),
    ('1080', '1080'),
    )
    types = models.CharField(choices=TYPES_CHOICES)
    movie_time = models.PositiveSmallIntegerField()
    description = models.TextField()
    movie_trailer = models.URLField()
    movie_image = models.ImageField(upload_to='movie_image/')
    status_movie = models.CharField(choices=STATUS_CHOICES)
    slogan = models.CharField(max_length=100)




    def __str__(self):
        return self.movie_name

class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_languages')
    language = models.CharField(max_length=32)
    video = models.FileField(upload_to='movie_video/')

    def __str__(self):
        return f'{self.movie}, {self.language}'

class Moments (models.Model):
    movie = models.ForeignKey(Movie, on_delete=models. CASCADE, related_name='moments')
    movie_moments = models.FileField(upload_to='movie_moments/')

    def __str__(self):
        return f'{self.movie}'

class Rating(models.Model):
    user = models.ForeignKey(Userprofile, on_delete=models. CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models. CASCADE, related_name='ratings')
    parent = models.ForeignKey('Movie', on_delete=models.CASCADE, null=True, blank=True)
    stars = models.PositiveIntegerField(choices=[(i, str(i))for i in range (1, 11)])
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def get_avg_rating(self):
        score = self.ratings.all()
        if score.exists():
            return round(sum([i.stars for i in score]) / score.count(), 2)
        return 0

    def get_count_people(self):
        return self.ratings.count()

    def __str__(self):
        return f'{self.user}, {self.movie}'

class Favorite(models.Model):
    user = models.OneToOneField(Userprofile, on_delete=models. CASCADE)


class FavoriteMovie(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models. CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models. CASCADE)

class History (models.Model):
    user = models.OneToOneField(Userprofile, on_delete=models. CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models. CASCADE)
    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.movie}'







