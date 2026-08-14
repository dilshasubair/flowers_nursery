from django.shortcuts import render, redirect
from  django.contrib.auth.models import auth,User
from django.contrib import messages
from django.views.generic import TemplateView
from django.contrib.auth import login
from django.views.generic.base import View

from django.core.mail import EmailMessage
from django.conf import settings
from nursery_app.models import Add_Products, Cart, UserType, appointment_staff, feedback, ratings, user_register,staff_register,UserType
# # Create yourfrom django.core.files.storage import FileSystemStorage
from django.core.files.storage import FileSystemStorage

class IndexView(TemplateView):
    template_name = 'staff/index.html'





class product_add(TemplateView):
    template_name = 'staff/add_products.html'
    def post(self , request,*args,**kwargs):
         com=staff_register.objects.get(user=self.request.user.id)
         name= request.POST['name']
         price= request.POST['rate']
         category= request.POST['category']
         qua= request.POST['quantity']
         descrip= request.POST['description']
         image = request.FILES['iimage']
         fii = FileSystemStorage()
         filesss = fii.save(image.name, image)
         pdt=  Add_Products()
         pdt.product_name = name
         pdt.rate = price
         pdt.category = category
         pdt.quantity = qua

         pdt.description= descrip
         pdt.product_image=filesss
         pdt.status="added"

         pdt.staff_id=com.id

         pdt.save()

         messages = "successfully added"
        
         return render(request,'staff/index.html',{'message':messages})    
    


class view_products(TemplateView):
    template_name = 'staff/product_view.html'
    def get_context_data(self, **kwargs):
        context = super(view_products,self).get_context_data(**kwargs)

        pdt_list = Add_Products.objects.all()

        context['pdt_list'] = pdt_list
        return context
    
class product_reject(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        Add_Products.objects.get(id=id).delete()

        return render(request,'staff/index.html',{'message':"Product Removed"})


class View_Booking(TemplateView):
    template_name = 'staff/view_booking.html'
    def get_context_data(self, **kwargs):
        context = super(View_Booking,self).get_context_data(**kwargs)
        boo = Cart.objects.filter(status='paid')

        context['boo'] = boo
        return context
    

    
class track(TemplateView):
    template_name='staff/track.html'
    def get_context_data(self, **kwargs):
        context = super(track,self).get_context_data(**kwargs)
        ca = Cart.objects.filter(status='paid')

        context['ca'] = ca
        return context
    
class Addtrack(TemplateView):
    template_name='staff/add_track.html'
    def post(self,request,*args,**kwargs):
        id = request.GET['id'] 
        track = request.POST['track']
        
        product =Cart.objects.get(id=id)
        product.track = request.POST['track']
        product.save()
        
        return render(request,'staff/index.html',{'message':"Track Updated"})
    
class View_feedback(TemplateView):
    template_name = 'staff/view_feedback.html'
    def get_context_data(self, **kwargs):
        context = super(View_feedback,self).get_context_data(**kwargs)
        feedb = feedback.objects.all()

        context['feedb'] = feedb
        return context
    
class appointmnt_view(TemplateView):
    template_name = 'staff/appointment_view.html'
    def get_context_data(self, **kwargs):
        context = super(appointmnt_view, self).get_context_data(**kwargs)
        com=staff_register.objects.get(user_id=self.request.user.id)
        doc =appointment_staff.objects.filter(staff_id=com.id, status="not approved")

        context['doc'] = doc
        return context

class user_approve(View):
    def dispatch(self, request, *args, **kwargs):
     id = request.GET['id']
     appoint = appointment_staff.objects.get(pk=id)
     appoint.status='approval'
     appoint.save()
     return redirect(request.META['HTTP_REFERER'])
      
class user_reject(View):
    def dispatch(self, request, *args, **kwargs):
        id = request.GET['id']
        appoint = appointment_staff.objects.get(pk=id)
        appoint.status='reject'
        appoint.save()
        return redirect(request.META['HTTP_REFERER'])
    
class View_rate(TemplateView):
    template_name = 'staff/view_rate.html'
    def get_context_data(self, **kwargs):
        context = super(View_rate,self).get_context_data(**kwargs)
        feedb = ratings.objects.all()

        context['feedb'] = feedb
        return context