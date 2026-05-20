from django.shortcuts import render, redirect
from .models import *
from django.conf import settings
from django.core.mail import EmailMessage
import random
import hashlib
from .forms import ProfileForm



# Create your views here.
def home(request):
    return render(request, 'home.html')

def course(request):
    course=Maincourse.objects.all()
    return render(request,'course.html',{"courses":course})

def coursedetail(request,id):
    detail=Subcourse.objects.get(id=id)
    syllabus = Coursecontent.objects.filter(subcourse=detail)
    return render(request, 'coursedetail.html', {
        'detail': detail,
        'syllabus': syllabus
    })

def registration(request):
    if request.method == 'POST':
        fullname = request.POST['name']
        dob = request.POST['date']
        gender = request.POST['gender']
        qualification = request.POST['edu'] 
        mobile = request.POST['mob']
        email = request.POST['email']
        guardname = request.POST['guard']
        guard_occu = request.POST['guardoccu']
        guard_mobile = request.POST['guardmob']
        course = request.POST['course']
        trainmode = request.POST['mode']
        location = request.POST['place']
        time = request.POST['time']
        address = request.POST['add']
        country = request.POST['country']
        state = request.POST['state']
        city = request.POST['city']
        pin = request.POST['post']
        if Registration.objects.filter(email=email).exists():
            return redirect('failure')
        si_register = Registration()
        si_register.fullname=fullname
        si_register.dob=dob
        si_register.gender=gender
        si_register.qualification=qualification
        si_register.mobile=mobile
        si_register.email=email
        si_register.guardname=guardname
        si_register.guard_mobile=guard_mobile
        si_register.guard_occupation=guard_occu
        si_register.guard_mobile=guard_mobile
        si_register.course=course
        si_register.train_mode=trainmode
        si_register.location=location
        si_register.timing=time
        si_register.address=address
        si_register.country=country
        si_register.state=state
        si_register.city=city
        si_register.pin=pin
        si_register.save()
        frommail = settings.EMAIL_HOST_USER
        sub = "Registration Succesfully"
        message = f"Hello {fullname}  Thankyou for registering at SCOPE INDIA."
        mail = EmailMessage(sub,message,frommail,[email])
        mail.send()
        return redirect('success')
    return render(request,'registration.html')

def success(request):
    return render(request, 'success.html')

def failure(request):
    return render(request, 'failure.html')

def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def login(request):
    return render(request,'login.html')


def login_enter(request):
    if request.method=='POST':
        uname=request.POST['uname']
        pword=request.POST['pword']
        encrypt_pword=hashlib.md5(pword.encode())
        check_pword=encrypt_pword.hexdigest()
        check_login=StudentLogin.objects.filter(username=uname,password=check_pword)
        keep_logged = request.POST.get('keep')
        if check_login.exists():
            request.session['student'] = uname
            if keep_logged:
                request.session.set_expiry(1209600)
            else:
                request.session.set_expiry(0)
            return redirect('dashboard')
        else:
            return render(request,'login.html',{'error':'Invalid username or password'})
    return render(request,'login.html')

def logout_out(request):
      request.session.flush()
      return redirect('login')

def success(request):
    return render(request,'success.html')

def failure(request):
    return render(request,'failure.html')
    
def first_time(request):
    if request.method=='POST':
        mail=request.POST['email']
        match=Registration.objects.filter(email=mail)
        request.session['Email_id']=mail
        if match.exists():
            login_exist = StudentLogin.objects.filter(username=mail)
            if login_exist.exists():
                return render(request,'first_time.html',{'error':'Password already created. Please login or use forgot password.'
})
            else:
                otp=random.randrange(1000,9999)
                request.session['otp']=str(otp)
                request.session['Email_id'] = mail
                request.session['purpose'] = 'create'
                sub='OTP'
                msg=f'Your OTP is {otp}'
                email_sent=EmailMessage(sub,msg,settings.EMAIL_HOST_USER,[mail])
                email_sent.send()
                return redirect('otp')
        else:
            return render(request,'first_time.html',{'error':'Not a registered mail'})
    return render(request,'first_time.html')
    
def otp(request):
    if request.method=="POST":
        getotp=request.POST['otp']
        value_otp=request.session['otp']
        if getotp==value_otp:
            return redirect('setpass')
        else:
            return render(request,'otp.html',{'error':'Wrong otp'})
    return render(request,'otp.html')
    
def password(request):
    if request.method=='POST':
        newpword=request.POST['password']
        encyrptpword=hashlib.md5(newpword.encode())
        newencodepword=encyrptpword.hexdigest()
        confpword=request.POST['confirm_password']
        encryptconf=hashlib.md5(confpword.encode())
        newconfpword=encryptconf.hexdigest()
        if newencodepword==newconfpword:
            purpose = request.session.get('purpose')
            if purpose=='create':
                username=request.session['Email_id']
                student = Registration.objects.get(email=username)
                newlogin=StudentLogin()
                newlogin.password=newconfpword
                newlogin.student_id=student
                newlogin.username=username
                newlogin.save()
                return redirect('login')
            elif purpose=='reset':
                get_user=request.session['forgotEmail_id']
                studentlogin = StudentLogin.objects.get( username=get_user)
                studentlogin.password = newconfpword
                studentlogin.save()
                request.session.pop('otp',None)
                request.session.pop('Email_id',None)
                request.session.pop('purpose',None)
                return redirect('login')
        else:
            return render(request,'setpassword.html',{'error':'Password doesnt match'})
    return render(request,'setpassword.html')

def forgotpassword(request):
    if request.method=='POST':
        mail=request.POST['email']
        match=Registration.objects.filter(email=mail)
        request.session['forgotEmail_id']=mail
        if match.exists():
                otp = random.randrange(1000,9999)
                request.session['otp'] = str(otp)
                request.session['Email_id'] = mail
                request.session['purpose'] = 'reset'
                Sub='Forgot Password OTP'
                msg=f'Your OTP is {otp}'
                forgot_mail=EmailMessage(Sub,msg,settings.EMAIL_HOST_USER,[mail])
                forgot_mail.send()
                return redirect('otp')
        else:
            return render(request,'first_time.html',{'error':'Email not found'})
    return render(request,'first_time.html')

def dashboard(request):
    if 'student' not in request.session:
        return redirect('login')
    get_user = request.session['student']
    student = StudentLogin.objects.get( username=get_user)
    if request.method == 'POST':
        if 'image' in request.FILES:
            student.file = request.FILES['image']
            student.save()
            return redirect('dashboard')
    return render(request,'dashboard.html',{ 'student':student,'page':'dashboard'} )

def profile(request):
    if 'student' not in request.session:
        return redirect('login')
    get_user = request.session['student']
    student = StudentLogin.objects.get( username=get_user)
    return render( request,'profile.html',{'student':student,'page':'profile'})

def studcourse(request):
    if 'student' not in request.session:
        return redirect('login')
    get_user = request.session['student']
    student = StudentLogin.objects.get(username=get_user)
    search_course = None
    search = request.GET.get('search')
    if search:
        search_course = Subcourse.objects.filter(subcourse_name__icontains=search )
    return render(request,'studcourse.html',{'student':student,'search_course':search_course,'page':'studcourse'})

def changepassword(request):
    if 'student' not in request.session:
        return redirect('login')
    get_user = request.session['student']
    student = StudentLogin.objects.get(username=get_user)
    msg=''
    if request.method=='POST':
        oldpword=request.POST['oldpassword']
        enc_old=hashlib.md5(oldpword.encode())
        encrypt_oldpword=enc_old.hexdigest()
        newpword=request.POST['newpassword']
        enc_new=hashlib.md5(newpword.encode())
        encrypt_newpword=enc_new.hexdigest()
        confpword=request.POST['confirmpassword']
        enc_change=hashlib.md5(confpword.encode())
        encrypt_confpword=enc_change.hexdigest()
        password_check=StudentLogin.objects.filter(username=get_user,password=encrypt_oldpword)
        if password_check.exists():
            if encrypt_newpword==encrypt_confpword:
                student.password = encrypt_confpword
                student.save()
                request.session.flush()
                return redirect('login')
            else:
                msg='Not Matched newpassword and confirm password'
        else:
            msg='Password Not match go to forgot password'
    return render(request,'changepassword.html',{'student':student,
            'page':'password',
            'error':msg})

def editprofile(request):
    if 'student' not in request.session:
        return redirect('login')
    get_user = request.session['student']
    student = StudentLogin.objects.get(username=get_user)
    profile = student.student_id
    form = ProfileForm(instance=profile)
    if request.method == 'POST':
        form = ProfileForm(request.POST,instance=profile)
        if form.is_valid():
            form.save()
    return render(request, 'editprofile.html',{'form':form,'student':student,'page':'editprofile'})
