from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name="home"),
    path('course/', views.course , name="course"),
    path('coursedetail/<int:id>/',views.coursedetail,name='coursedetail'),
    path('registration/', views.registration ,name="registration"),
    path('success/',views.success, name='success'),
    path('failure/',views.failure, name='failure'),
    path('about/', views.about, name="about"),
    path('contact/', views.contact ,name="contact"),
    path('login/', views.login, name="login"),
    path('firsttime/',views.first_time,name='first'),
    path('otp/',views.otp,name='otp'),
    path('setpassword/',views.password,name='setpass'),
    path('logout/',views.logout_out,name='logout'),
    path('forgotpassword/',views.forgotpassword,name='forgot'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('profile/',views.profile,name='profile'),
    path('changepassword/',views.changepassword,name='changepassword'),
    path('studentcourse/',views.studcourse,name='studcourse'),
    path('editprofile/',views.editprofile,name='editprofile'),
    path('login_enter/', views.login_enter, name='login_enter')
]
