from datetime import datetime
from django.db.models import Sum
from django.shortcuts import render, redirect
from  django.contrib.auth.models import auth,User
from django.contrib import messages
from django.views.generic import TemplateView
from django.contrib.auth import login
from django.views.generic.base import View

from django.core.mail import EmailMessage
from django.conf import settings

from nursery_app.models import Add_Products, Cart, UserType, appointment_staff, feedback, ratings, staff_register,Booking,user_register
# from nursery_app.models import UserType, user_register,staff_register,UserType
# # Create your views here.

class IndexView(TemplateView):
    template_name = 'admin/index.html'

class view_products(TemplateView):
    template_name="admin/view_items.html"
    def get_context_data(self, **kwargs):
        context = super(view_products,self).get_context_data(**kwargs)
        pd = Add_Products.objects.all( )

        context['pd'] = pd
        return context
    


    
class View_Booking(TemplateView):
    template_name = 'admin/view_booking.html'
    def get_context_data(self, **kwargs):
        context = super(View_Booking,self).get_context_data(**kwargs)
        boo = Cart.objects.filter(status='paid')

        context['boo'] = boo
        return context
    def post(self, request, *args, **kwargs):
        strt_date = request.POST['strt_date']
        end_date = request.POST['end_date']
        host = Cart.objects.filter(date__gte=strt_date,date__lte=end_date)
        return render(request, 'admin/view_booking.html', {'boo':host})
    
class view_report(TemplateView):
    template_name = 'admin/reports.html'
    
    def post(self, request, *args, **kwargs):
        start_date_str = request.POST['txtfrom']
        end_date_str = request.POST['txtto']
        
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date() if start_date_str else None
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date() if end_date_str else None
        
        booking_data = Booking.objects.filter(
            date__range=[start_date, end_date],
            status='paid'
        ).select_related('user')

        grand_total = booking_data.aggregate(Sum('total'))['total__sum']
        
        context = {
            'booking_data': booking_data,
            'grand_total': grand_total or 0,
        }
        return render(request, self.template_name, context)

    




    
class view_staff(TemplateView):
    template_name="admin/view_staffs.html"
    def get_context_data(self, **kwargs):
        context = super(view_staff,self).get_context_data(**kwargs)
        agentz = staff_register.objects.all( )

        context['agentz'] = agentz
        return context
    
class View_appoint(TemplateView):
    template_name = 'admin/appointment.html'
    def get_context_data(self, **kwargs):
        context = super(View_appoint,self).get_context_data(**kwargs)
    
        acc = appointment_staff.objects.all()

        context['acc'] = acc
        return context
    
class View_feedback(TemplateView):
    template_name = 'admin/view_feedback.html'
    def get_context_data(self, **kwargs):
        context = super(View_feedback,self).get_context_data(**kwargs)
        feedb = feedback.objects.all()

        context['feedb'] = feedb
        return context
    
class Viewtrack(TemplateView):
    template_name='admin/track.html'
    def get_context_data(self, **kwargs):
        context = super(Viewtrack,self).get_context_data(**kwargs)
        ca = Cart.objects.filter(status='paid')

        context['ca'] = ca
        return context
    
class View_rate(TemplateView):
    template_name = 'admin/view_rate.html'
    def get_context_data(self, **kwargs):
        context = super(View_rate,self).get_context_data(**kwargs)
        feedb = ratings.objects.all()

        context['feedb'] = feedb
        return context
    

