from django.db import models
from django.db.models.base import CASCADE

# Create your models here.
class Maincourse(models.Model):
    maincourse_name = models.CharField(max_length=100)
    def __str__(self):
        return self.maincourse_name

class Subcourse(models.Model):
    subcourse_name = models.CharField(max_length=100)
    maincourse_course = models.ForeignKey(Maincourse, on_delete=CASCADE,null=True)
    course_title = models.CharField(max_length=50,null=True)
    course_duration = models.CharField(max_length=100, null=True)
    course_timing =models.CharField(max_length=50, null=True)
    next_batch = models.DateField(null=True)
    def __str__(self):
        return self.subcourse_name

class Coursecontent(models.Model):
    subcourse = models.ForeignKey(Subcourse,on_delete=CASCADE,null=True)
    title = models.CharField(max_length=100,blank=True)
    def __str__(self):
        return self.title

class Registration(models.Model):
    fullname = models.CharField(max_length=100, blank=False)
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=50, blank=False)
    qualification = models.CharField(max_length=100, blank=False, null=True)
    mobile = models.CharField(max_length=12, blank=True)
    email = models.EmailField(max_length=250, blank=False,unique = True)
    guardname = models.CharField(max_length=50,blank=False, null=True)
    guard_occupation = models.CharField(max_length=100,blank=False, null=True)
    guard_mobile = models.CharField(max_length=12, blank=True, null=True)
    course = models.CharField(max_length=50, blank=False)
    train_mode = models.CharField(max_length=50, null=True, blank=True)
    location = models.CharField(max_length=100, blank=True,null=True)
    timing = models.TextField(null=True,blank=True)
    address = models.TextField(null=True,blank=True)
    country = models.CharField(max_length=50, blank=True, null=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)
    pin = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.fullname
    

class StudentLogin(models.Model):
    student_id=models.OneToOneField(Registration,on_delete=models.CASCADE )
    username=models.EmailField(unique=True)
    password=models.CharField(max_length=255,null=False)
    file=models.ImageField(upload_to='profile/', null=True, blank=True)
    def __str__(self):
        return self.username
    