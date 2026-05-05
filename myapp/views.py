from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')
def course(request):
    return render(request, 'course.html')
def registration(request):
    return render(request,'registration.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def login(request):
    return render(request,'login.html')
