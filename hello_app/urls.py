from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello_world, name='hello_world'),
    path('api/weather/', views.get_weather_data, name='get_weather_data'),
]
