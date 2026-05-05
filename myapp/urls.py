from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name="home"),
    path('course/', views.course , name="course"),
    path('registration/', views.registration ,name="registration"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact ,name="contact"),
    path('login/', views.login, name="login"),
]
