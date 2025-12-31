from django.shortcuts import render,redirect
#from  . models import Student,Admin
from  . models import *
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
import datetime
# Create your views here.
def index(request):
    return render(request,'index.html')


def login(request):
    
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['password']
        
        try:
            if email=='' or password=='':
                return redirect('mainapp:login')
            else:
                stu=Student.objects.get(email=email)
                if(stu.password==password):
                    request.session['student']=stu.uid
                    return redirect("studentapp:dash")
                else:
                    return redirect('mainapp:login')
        except:
            return redirect('mainapp:login')
    return render(request,'login.html')


def reg(request):
    if request.method=="POST":
        name=request.POST['name']
        number=request.POST['number']
        email=request.POST['email']
        password=request.POST['password']
        stu=Student.objects.create(name=name,email=email,password=password,number=number)
        stu.save()
        # Send Email After Successful Registration
        context = {
            'name': name,
            'email': email,
            'password': password,
            'year': datetime.datetime.now().year
        }
        html_content = render_to_string('email.html', context)
        subject = "Welcome to REC Gonda Smart Canteen"
        from_email = settings.EMAIL_HOST_USER
        to = [email]

        msg = EmailMultiAlternatives(subject, '', from_email, to)
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        return redirect('mainapp:login')
    return render (request,'reg.html') 

def about(r):
    return render(r,'about.html')

def adminlogin(request):
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['password']
        try:
            if email=='' or password=='':
                return redirect('mainapp:adminlogin')
            else:
                ad=Admin.objects.get(email=email)
                if(ad.password==password):
                    return redirect('adminapp:dash')
                else:
                    return redirect("mainapp:adminlogin")
        except:
            return redirect("mainapp:adminlogin")
    return render (request,'adlogin.html')

def logout(request):
    del request.session['student']
    return redirect('mainapp:login')




