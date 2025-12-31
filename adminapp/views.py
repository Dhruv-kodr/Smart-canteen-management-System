from django.shortcuts import render,redirect
from mainapp.models import *
from .models import Product
from studentapp.models import *
import datetime
from django.conf import settings
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives


# Create your views here.

def send_order_status_email(student_email, student_name, order_id, product_name, status): 
    context = {
        'name': student_name,
        'order_id': order_id,
        'product_name': product_name,
        'status': status.capitalize(),
        'year': datetime.datetime.now().year
    }

    subject = f"Your Order #{order_id} is now {status.capitalize()}"
    from_email = settings.EMAIL_HOST_USER
    to = [student_email]

    html_content = render_to_string('order_status_email.html', context)
    msg = EmailMultiAlternatives(subject, '', from_email, to)
    msg.attach_alternative(html_content, "text/html")
    msg.send()

def index(request):
    try:
        s=Student.objects.all()
        sl=len(s)
        p=Product.objects.all()
        pl=len(p)
        o=Order.objects.all()
        ol=len(o)
        peno=Order.objects.filter(status='pending')
        penl=len(peno)
        proo=Order.objects.filter(status='proccessing')
        prol=len(proo)
        cano=Order.objects.filter(status='cancelled')
        canl=len(cano)
        delivero=Order.objects.filter(status='delivered')
        deliverl=len(delivero)
        return render (request,'adminhome.html',locals())
    except:
        return redirect('mainapp:adlogin')

def edit(request,id):
    try:
        per =Student.objects.get(uid=id)
        if request.method=="POST":
            name=request.POST['name']
            email=request.POST['email']
            number=request.POST['number']
            Student.objects.filter(uid=id).update(name=name,email=email,number=number)
            return redirect('adminapp:view')
        return render(request,'edit.html',{'per':per})
    except:
        return redirect('mainapp:adlogin')

def delete(request,id):
    try:
        Student.objects.filter(uid=id).delete()
        return redirect('adminapp:view')
    except:
        return redirect('mainapp:adlogin')
def view(r):
    try:
        per=Student.objects.all()
        return render(r,'view.html',{'per':per})
    except:
        return redirect('mainapp:adlogin')
    
def addproduct(request):
    try:
        if request.method=="POST":
            name=request.POST['name']
            price=request.POST['price']
            cat=request.POST['cat']
            pic=request.FILES['pic']
            desc=request.POST['desc']
            pro =Product.objects.create(name=name,price=price,cat=cat,pic=pic,desc=desc)
            pro.save()
            return redirect('adminapp:addproduct')
        return render(request,'addproduct.html')
    except:
        return redirect('mainapp:adlogin')

def viewproduct(request):
    try:
        pro=Product.objects.all()
        return render(request,"viewproduct.html",{"pro":pro})
    except:
        return redirect('mainapp:adlogin')
    
def editpro(request,id):
    try:
        pro=Product.objects.get(id=id)
        if request.method=="POST":
            name=request.POST['name']
            price=request.POST['price']
            cat=request.POST['cat']
            desc=request.POST['desc']
            pro=Product.objects.get(id=id)
            pro.name=name
            pro.price=price
            pro.cat=cat
            pro.desc=desc
            # if request.FILES['pic]:
            #     pro.pic=pic
            pro.save()
            return redirect('adminapp:viewproduct')
        return render(request,'editpro.html',{'pro':pro})
    except:
        return redirect('mainapp:adlogin')
def deletepro(request,id):
    try:
        Product.objects.filter(id=id).delete()
        return redirect('adminapp:viewproduct')
    except:
        return redirect('mainapp:adlogin')
def penorder(request):
    try:
        po=Order.objects.filter(status='pending')
        for i in po:
            p=Product.objects.get(id=i.pid)
            i.proname = p.name
            s = Student.objects.get(uid=i.uid)
            i.stuname= s.name
        return render(request,'penorder.html',locals())
    except:
        return redirect('mainapp:adlogin')
def prorder(request,id):
    try:
        pr =Order.objects.get(id=id)
        pr.status="proccessing" 
        pr.save()
        student = Student.objects.get(uid=pr.uid)
        product = Product.objects.get(id=pr.pid)

        send_order_status_email(student.email, student.name, pr.id, product.name,pr.status)
        return redirect('adminapp:proorder')
    except:
        return redirect('mainapp:adlogin')
def proorder(request):
    try:
        pr=Order.objects.filter(status='proccessing')
        for i in pr:
            p=Product.objects.get(id=i.pid)
            i.proname = p.name
            s = Student.objects.get(uid=i.uid)
            i.stuname= s.name
        return render(request,'proorder.html',locals())
    except:
        return redirect('mainapp:adlogin')
def deorder(request,id):
    try:
        pr=Order.objects.get(id=id)
        pr.status="delivered"
        pr.save()
        student = Student.objects.get(uid=pr.uid)
        product = Product.objects.get(id=pr.pid)

        send_order_status_email(student.email, student.name, pr.id, product.name,pr.status)
        return redirect('adminapp:deliverorder')
    except:
        return redirect('mainapp:adlogin')
def cnorder(request,id):
    try:
        pr =Order.objects.get(id=id)
        pr.status="cancelled"
        pr.save()
        student = Student.objects.get(uid=pr.uid)
        product = Product.objects.get(id=pr.pid)

        send_order_status_email(student.email, student.name, pr.id, product.name,pr.status)
        return redirect('adminapp:penorder')
    except:
        return redirect('mainapp:adlogin')
def canorder(request):
    try:
        cn=Order.objects.filter(status='cancelled')
        for i in cn:
            p=Product.objects.get(id=i.pid)
            i.proname = p.name
            s = Student.objects.get(uid=i.uid)
            i.stuname= s.name
        return render(request,'canorder.html',locals())
    except:
        return redirect('mainapp:adlogin')
def deliverorder(request):
    try:
        de=Order.objects.filter(status='delivered')
        for i in de:
            p=Product.objects.get(id=i.pid)
            i.proname = p.name
            s = Student.objects.get(uid=i.uid)
            i.stuname= s.name
        return render(request,'deliverorder.html',locals())
    except:
        return redirect('mainapp:adlogin')