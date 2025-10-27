from django.urls import path

from signalapp.views import home

urlpatterns = [
    path('home/', home, name='home'),
]
