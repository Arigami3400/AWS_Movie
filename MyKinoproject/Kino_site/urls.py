from django.urls import path , include
from rest_framework import routers
from .views import (UserprofileViewSet, CountryListAPIVIew, CountryDetailAPIView, DirectorListAPIView,
                    DirectorDetailAPIView,
                    ActorListAPIView, ActorDetailAPIView, MovieListAPIView, MovieLanguageViewSet, GenreListAPIView,
                    RatingViewSet, HistoryViewSet, FavoriteMovieViewSet, FavoriteViewSet,
                    MomentsViewSet, MovieDetailAPIView, GenreDetailAPIView,)



router = routers.SimpleRouter()
router.register(r'users', UserprofileViewSet, basename='users')
router.register(r'ratings', RatingViewSet, basename='ratings')
router.register(r'histories', HistoryViewSet, basename='histories')
router.register(r'favorite_movies', FavoriteMovieViewSet, basename='favorite_movies')
router.register(r'favorites', FavoriteViewSet, basename='favorites')
router.register(r'movie_langua', MovieLanguageViewSet, basename='movie_languages')
router.register(r'movie_moments', MomentsViewSet, basename='moments')


urlpatterns = [
    path('', include(router.urls)),
    path ('movie/', MovieListAPIView.as_view(), name='movie_list'),
    path ('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path ('country/', CountryListAPIVIew.as_view(), name='country_list'),
    path ('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country_detail'),
    path ('director/', DirectorListAPIView.as_view(), name= 'director_list'),
    path ('director/<int:pk>/', DirectorDetailAPIView.as_view(), name= 'director_detail'),
    path ('actor/', ActorListAPIView.as_view(), name='actor_list'),
    path ('actor/<int:pk>/', ActorDetailAPIView.as_view(), name= 'actor_detail'),
    path ('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path ('genre/<int:pk>/', GenreDetailAPIView. as_view(), name='genre_detail'),
]