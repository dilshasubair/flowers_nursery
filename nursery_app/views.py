from django.shortcuts import render, redirect
from  django.contrib.auth.models import auth,User
from django.contrib import messages
from django.views.generic import TemplateView
from django.contrib.auth import login
from django.views.generic.base import View

from django.core.mail import EmailMessage
from django.conf import settings
from nursery_app.models import UserType, user_register,staff_register,UserType
# # Create your views here.

class IndexView(TemplateView):
    template_name = 'index.html'


class user_registration(TemplateView):
    template_name="userreg.html"
    def post(self,request,*args,**kwargs):
        name=request.POST['name']
        mobile=request.POST['mobile']
        email=request.POST['email']
        
        
        address=request.POST['address']
        password=request.POST['password']
        try:
            user = User.objects.create_user(first_name=name,email=email,password=password,username=email,last_name='1')
            user.save()
            tableu=user_register()
            tableu.user =user
            tableu.mobile =mobile
           
            tableu.address = address
            
            tableu.save()
            usertype = UserType()
            usertype.user = user
            usertype.type ='user'
            usertype.save()
            messages = "Successfully Registered"
            return render(request,'index.html',{'message':messages})
        except:
            messages = "Enter Another Username, user already exist"
            return render(request,'index.html',{'message':messages})
        


class staff_registration(TemplateView):
    template_name="staffreg.html"
    def post(self,request,*args,**kwargs):
        name=request.POST['name']
        mobile=request.POST['mobile']
        email=request.POST['email']
        
        
        address=request.POST['address']
        password=request.POST['password']
        try:
            user = User.objects.create_user(first_name=name,email=email,password=password,username=email,last_name='1')
            user.save()
            tableu=staff_register()
            tableu.user =user
            tableu.mobile =mobile
           
            tableu.address = address
            
            tableu.save()
            usertype = UserType()
            usertype.user = user
            usertype.type ='staff'
            usertype.save()
            messages = "Successfully Registered"
            return render(request,'index.html',{'message':messages})
        except:
            messages = "Enter Another Username, user already exist"
            return render(request,'index.html',{'message':messages})
        


class login_view(TemplateView):
    template_name="login.html"
    def post(self,request,*args,**kwargs):
        username=request.POST['username']
        print(username)
        password =request.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not  None:
            login(request,user)
            if user.last_name=='1':
                if user.is_superuser:
                    return redirect('/admin')
                elif UserType.objects.get(user_id=user.id).type=="user":
                    return redirect('/user/view_Product')
                elif UserType.objects.get(user_id=user.id).type == "staff":
                    return redirect('/staff')
                elif UserType.objects.get(user_id=user.id).type == "delieveryagent":
                    return redirect('/delieveryagent')
                else:
                    return render(request,'login.html',{'message':" User Account Not Authenticated"})

            else:
                return render(request,'login.html',{'message':" User Account Not Authenticated"})
        else:
            return render(request,'index.html',{'message':"Invalid Username or Password"})


