from django.urls import path
from . import views



urlpatterns = [
    path('hotelfinder/',views.hero_page),
    path("search-hotels/", views.search_hotels),
]