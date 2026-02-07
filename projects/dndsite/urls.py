from django.urls import path
from dnd_site.views import HomeView, WeatherView, WildMagicView
from dnd_site.api import getwildmagic

# page views
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('weather', WeatherView.as_view(), name='weather'),
    path('wildmagic', WildMagicView.as_view(), name='wildmagic'),
]

# api views
urlpatterns += [
    path("api/getwildmagicvalue/<int:roll>/", getwildmagic, name="getwildmagic")
]
