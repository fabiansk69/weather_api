from django.urls import path
from .views import WeatherRecordList, FetchWeatherView

urlpatterns = [
    path('weather/', WeatherRecordList.as_view(), name='weather-list'),
    path('fetch-weather/', FetchWeatherView.as_view(), name='fetch-weather'),
]
