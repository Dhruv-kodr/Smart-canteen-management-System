from django.shortcuts import render,redirect
from adminapp.models import *
from mainapp.models import*
from studentapp.models import *
# Create your views here.
def index(request):
    try:
        if request.session['student']!=None:
            id=request.session['student']
            stu=Student.objects.get(uid=id)
            o=Order.objects.filter(uid=id)
            ol=len(o)
            p=Product.objects.all()
            pl=len(p)
            peno=Order.objects.filter(status='pending')
            penl=len(peno)
            proo=Order.objects.filter(status='proccessing')
            prol=len(proo)
            cano=Order.objects.filter(status='cancelled')
            canl=len(cano)
            delivero=Order.objects.filter(status='delivered')
            deliverl=len(delivero)
            
            return render(request,'stuhome.html',locals())
        else:
            return redirect('mainapp:login')
    except:
        return redirect("mainapp:login")   

def menu(request):
    try:
        id=request.session['student']
        pro=Product.objects.all()
        return render(request,'menu.html',{'pro':pro})
    except:
        return redirect("mainapp:login")

def cart(request,id):
    try:
        uid =request.session['student']
        try:
            c=Cart.objects.get(pid=id,uid=uid)
            c.qty=int(c.qty)+1
            c.save()
        except:
            c=Cart.objects.create(pid=id,uid=uid,qty=1)
        return redirect("studentapp:menu") 
    except:
        return redirect("mainapp:login")

def buycart(request,id):
    try:
        uid =request.session['student']
        try:
            c=Cart.objects.get(pid=id,uid=uid)
            c.qty=int(c.qty)+1
            c.save()
        except:
            c=Cart.objects.create(pid=id,uid=uid,qty=1)
        return redirect("studentapp:viewcart") 
    except:
        return redirect("mainapp:login")

def viewcart(request):
    try:
        uid = request.session['student']
        c=Cart.objects.filter(uid=uid)
        for i in c:
            pro=Product.objects.get(id=i.pid)
            i.proname=pro.name
            i.proprice = float(pro.price)*int(i.qty)
            i.proimg = pro.pic
        return render(request,'viewcart.html',{'c':c})
    except:
        return redirect("mainapp:login")

def addcart(request,id):
    try:
        c=Cart.objects.get(id=id)
        c.qty=int(c.qty)+1
        c.save()
        return redirect('studentapp:viewcart')
    except:
        return redirect("mainapp:login")

def subcart(request,id):
    try:
        c=Cart.objects.get(id=id)
        c.qty=int(c.qty)-1
        c.save()
        return redirect('studentapp:viewcart')
    except:
        return redirect('mainapp:login')

def delcart(request,id):
    try:
        Cart.objects.filter(id=id).delete()
        return redirect('studentapp:viewcart')
    except:
        return redirect('mainapp:login')


# def subcart(request,id):
#     c=Cart.objects.get(id=id)
#     if int(c.qty)>1:
#         c.qty=int(c.qty)-1
#         c.save()
#     else:
#         c.delete()
#     return redirect('studentapp:viewcart')

def buy(request,id):
    try:
        if request.method=='POST':
            ammount = request.POST['ammount']
            qty= request.POST['qty']
            mode = request.POST['p']
            cr =Cart.objects.get(id=id)
            pid=cr.pid
            uid = request.session['student']
            ord =Order()
            ord.uid = uid
            ord.pid = pid
            ord.qty = qty
            ord.ammount = ammount
            ord.mode = mode
            if mode == 'op':
                transactionid = request.POST['transaction']
                ord.transactionid = transactionid
            ord.save()    
            Cart.objects.filter(id=id).delete()
            return redirect('studentapp:viewcart')
        cr =Cart.objects.get(id=id)
        pr=Product.objects.get(id=cr.pid)
        tp=float(pr.price)*int(cr.qty)
        st = Student.objects.get(uid=cr.uid)
        
        return render(request,'buy.html',locals())
    except:
        return redirect('mainapp:login')

def order(request): 
    try:
        id = request.session['student']
        po=Order.objects.filter(uid=id,status='pending')
        for i in po:
            p=Product.objects.get(id=i.pid)
            i.proname = p.name
            
        pr=Order.objects.filter(uid=id,status='proccessing')
        for j in pr:
            p=Product.objects.get(id=j.pid)
            j.proname = p.name
            
        ca=Order.objects.filter(uid=id,status='cancelled')
        for k in ca:
            p=Product.objects.get(id=k.pid)
            k.proname = p.name
        
        return render(request,'order.html',locals())
    except:
        return redirect('mainapp:login')

def feedback(request):
    try:
        if request.method=="POST":
            details = request.POST['details']
            name = request.POST['name']
            desc = request.POST['desc']
            uid = request.session['student']
            fb = Feedbacks.objects.create(uid=uid,details=details,name=name,desc=desc)
            fb.save()
            return redirect('studentapp:dash')
        return render(request,'feedback.html')
    except:
        return redirect('mainapp:login')

def viewfeedback(request):
    try:
        id = request.session['student']
        fb = Feedbacks.objects.filter(uid=id)
        
        return render(request,'viewfeedback.html',{"fb": fb})
    except:
        return redirect('mainapp:login')

def buyall(request):
    try:
        if request.method=="POST":
            cr=Cart.objects.filter(uid=request.session['student'])
            for i in cr:
                pr=Product.objects.get(id=i.pid)
                st =Student.objects.get(uid=i.uid)
                ord=Order()
                ord.ammount=float(i.qty)*float(pr.price)
                ord.pid=pr.id
                ord.uid=i.uid
                ord.qty=i.qty
                ord.mode=request.POST['p']
                if request.POST['p'] == 'op':
                    transactionid = request.POST['transaction']
                    ord.transactionid = request.POST['transaction']
                ord.save()
            Cart.objects.filter(uid=request.session['student']).delete()
                            
        uid = request.session['student']
        cr =Cart.objects.filter(uid=uid)
        
        tp=0
        tpro = len(cr)
        for i in cr:
            pr=Product.objects.get(id=i.pid)
            i.proname=pr.name
            i.price=pr.price
            tp=tp+float(pr.price)*int(i.qty)
        st=Student.objects.get(uid=request.session['student'])
        
        return render(request,'buyall.html',locals())
    except:
         return redirect('mainapp:login')
   
