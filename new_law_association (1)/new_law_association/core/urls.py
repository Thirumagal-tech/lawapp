from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("lawyers/", views.lawyer_list, name="lawyer_list"),
    path("lawyers/<slug:slug>/", views.lawyer_detail, name="lawyer_detail"),
    path("practice-areas/", views.practice_areas, name="practice_areas"),
    path("appointment/", views.appointment, name="appointment"),
]
