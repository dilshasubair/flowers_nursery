import datetime
from django.shortcuts import render, redirect
from  django.contrib.auth.models import auth,User
from django.contrib import messages
from django.views.generic import TemplateView
from django.contrib.auth import login
from django.views.generic.base import View
from django.http import HttpResponseRedirect
from django.urls import reverse
from datetime import date


from django.core.mail import EmailMessage
from django.conf import settings

from nursery_app.models import Add_Products, Booking, Cart, appointment_staff, feedback, ratings, ratings, staff_register, user_register,Add_address
# from nursery_app.models import UserType, user_register,staff_register,UserType
# # Create your views here.

class IndexView(TemplateView):
    template_name = 'user/index.html'


class view_Product(TemplateView):
    template_name = 'user/view_products.html'
    def get_context_data(self, **kwargs):
        context = super(view_Product, self).get_context_data(**kwargs)
        pro = Add_Products.objects.all()
        context['pro'] = pro
        return context
    def post(self, request,*args, **kwargs):
        cat = request.POST['category']
        host = Add_Products.objects.filter(category__icontains=cat)
        return render(request, 'user/view_products.html', {'pro':host}) 

class AddDeliveryAddressView(TemplateView):
    template_name = 'user/delivery_address.html'

    def post(self, request, *args, **kwargs):
        user = user_register.objects.get(user_id=self.request.user.id)
        name = request.POST['name']
        phone = request.POST['phone']
        housename = request.POST['housename']
        areaname = request.POST['areaname']
        pincode = request.POST['pincode']
        city = request.POST['city']

        dl_ad = Add_address()
        dl_ad.name = name
        dl_ad.phone = phone
        dl_ad.housename = housename
        dl_ad.areaname = areaname
        dl_ad.pincode = pincode
        dl_ad.city = city
        dl_ad.user = user  # Use the ForeignKey relationship to set the user
        
        dl_ad.save()

        return HttpResponseRedirect('check_out')
    
class product_detail_view(TemplateView):
    template_name = 'user/product.html'
    def get_context_data(self, **kwargs):
        context = super(product_detail_view,self).get_context_data(**kwargs)
        id= self.request.GET['id']
        pr = Add_Products.objects.filter(id=id)
        
        context['pr'] = pr
        return context
    
    def post(self , request,*args,**kwargs):
        user = user_register.objects.get(user_id=self.request.user.id)
        quantity=request.POST['quantity']
        id= self.request.GET['id']
        pr = Add_Products.objects.get(id=id)
        price=pr.rate
        
        Total= int(quantity)*int(price)
        a=int(pr.quantity)-int(quantity)
        if a < 0:
            return render(request,'user/index.html',{'message':" Out Of Stock"})
        
        else:
             #pr.quantity=a
             #pr.save()
             existing_cart_item = Cart.objects.filter(user_id=user.id, product_id=pr.id,status="added").first()

        if existing_cart_item:
                existing_cart_item.quantity += int(quantity)
                existing_cart_item.total = int(existing_cart_item.total) + Total
                existing_cart_item.save()
        else:
                se = Cart()
                se.user_id=user.id
                se.product_id=pr.id
                se.quantity=quantity
                se.status='added'
                se.total=Total
                se.save()
        
        return render(request, 'user/index.html', {'message': "successfully added"})
        
class viewcart(TemplateView):
    template_name = 'user/cart.html'
    def get_context_data(self, **kwargs):
        context = super(viewcart, self).get_context_data(**kwargs)
        # user = User.objects.get(id=self.request.user.id)
        # id =self.request.GET['id']

        shop=user_register.objects.get(user_id=self.request.user.id)

        ct = Cart.objects.filter( status='added',user_id=shop.id)


        total = 0
        for i in ct:
            total = total + int(i.total)

        context['ct'] = ct
        context['asz'] = total

        return context
    def post(self, request, *args, **kwargs):
        user = user_register.objects.get(user_id=self.request.user.id)
        cart_items = Cart.objects.filter(status='added', user_id=user.id)

        for cart_item in cart_items:
            quantity_key = f"quantity_{cart_item.id}"
            new_quantity = int(request.POST.get(quantity_key, 0))
            if new_quantity > 0:
                cart_item.quantity = new_quantity
                cart_item.total = cart_item.product.price * new_quantity
                cart_item.save()
            else:
                product = cart_item.product
                product.quantity += cart_item.quantity
                product.save()
                cart_item.delete()

        return redirect('viewcart')
class product_detail_view(TemplateView):
    template_name = 'user/product.html'
    def get_context_data(self, **kwargs):
        context = super(product_detail_view,self).get_context_data(**kwargs)
        id= self.request.GET['id']
        pr = Add_Products.objects.filter(id=id)
        
        context['pr'] = pr
        return context
    
    def post(self , request,*args,**kwargs):
        user=user_register.objects.get(user_id=self.request.user.id)
        quantity=request.POST['quantity']
        id= self.request.GET['id']
        pr = Add_Products.objects.get(id=id)
        price=pr.rate
        
        Total= int(quantity)*int(price)
        a=int(pr.quantity)-int(quantity)
        if a < 0: 
            return render(request,'user/index.html',{'message':" Out Of Stock"})
        
        else:
             #pr.quantity=a
             #pr.save()
             existing_cart_item = Cart.objects.filter(user_id=user.id, product_id=pr.id,status="added").first()

        if existing_cart_item:
                existing_cart_item.quantity += int(quantity)
                existing_cart_item.total = int(existing_cart_item.total) + Total
                existing_cart_item.save()
        else:
                se = Cart()
                se.user_id=user.id
                se.product_id=pr.id
                se.quantity=quantity
                se.status='added'
                se.total=Total
                se.save()
        
        return render(request, 'user/index.html', {'message': "successfully added"})
        
class viewcart(TemplateView):
    template_name = 'user/cart.html'
    def get_context_data(self, **kwargs):
        context = super(viewcart, self).get_context_data(**kwargs)
        # user = User.objects.get(id=self.request.user.id)
        # id =self.request.GET['id']

        user=user_register.objects.get(user_id=self.request.user.id)

        ct = Cart.objects.filter(status='added', user_id=user.id)


        total = 0
        for i in ct:
            total = total + int(i.total)

        context['ct'] = ct
        context['asz'] = total

        return context
    
class RejectcartView(TemplateView):
    def dispatch(self, request):
        user = user_register.objects.get(user_id=self.request.user.id)
        cart_items=Cart.objects.filter(user_id=user.id)
        for cart_item in cart_items:
            product = cart_item.product
            #product.quantity += cart_item.quantity
            id= self.request.GET['id']
            product.save()
            id= self.request.GET['id']
            Cart.objects.filter(id=id).delete()

        return redirect(request.META['HTTP_REFERER'])
    

    

# class checkout(TemplateView):
#     template_name = 'user/payment.html'
#     def get_context_data(self, **kwargs):
#         context = super(checkout, self).get_context_data(**kwargs)
#         # user = User.objects.get(id=self.request.user.id)
#         # id =self.request.GET['id']

#         user=user_register.objects.get(user_id=self.request.user.id)


#         ct = Cart.objects.filter(status='added', user_id=user.id)

#         total = 0
#         for i in ct:
#             total = total + int(i.total)

#         context['ct'] = ct
#         context['asz'] = total

#         return context

# class payments(TemplateView):
#     template_name= 'user/payment.html'
#     def dispatch(self,request,*args,**kwargs):

#         user=user_register.objects.get(user_id=self.request.user.id)


#         ch = Cart.objects.filter(user_id=user.id,status='added')


#         print(ch)
#         for i in ch:
#             i.status='paid'
#             i.save()

#         return render(request,'user/index.html',{'message':" payment Successfull, Check Booking Details"})
    
class checkout(TemplateView):
    template_name = 'user/payment.html'
    def get_context_data(self, **kwargs):
        context = super(checkout, self).get_context_data(**kwargs)
        today = date.today().isoformat()
        context = {'today': today}
        user = user_register.objects.get(user_id=self.request.user.id)
        ct = Cart.objects.filter(status='added',user_id=user.id)
        total = 0
        for cart_item in ct:
            total += int(cart_item.total)
        context['ct'] = ct
        context['asz'] = total
        
        

        return context

    def post(self, request, *args, **kwargs):
        user = user_register.objects.get(user_id=self.request.user.id)
        cart_items =Cart.objects.filter(status='added', user_id=user.id)

        total_amount = 0
        for cart_item in cart_items:
            total_amount += int(cart_item.total)

        bookings = Booking.objects.create(
            user=user,
            status='added', 
            total=str(total_amount),
        )

        for cart_item in cart_items:
            cart_item.booking = bookings
            cart_item.date=datetime.date.today()


            cart_item.save()

        return render(request, 'user/index.html', {'message': "successfully added"})


class payments(TemplateView):
    template_name= 'user/payment.html'
    def dispatch(self, request, *args, **kwargs):
        user = user_register.objects.get(user_id=self.request.user.id)
        cart_items = Cart.objects.filter(user_id=user.id,status = 'added')

        total_amount = 0
        for cart_item in cart_items:
            total_amount += int(cart_item.total)

        

        bookings = Booking.objects.create(
            user=user,
            status='paid',
            date = datetime.date.today(),
            total=str(total_amount),
            
        )

        for cart_item in cart_items:
            cart_item.booking = bookings
            cart_item.date=datetime.date.today()

            cart_item.status = 'paid'
            product = cart_item.product                    
            product.quantity-=cart_item.quantity
            product.save()
            cart_item.save()


        return render(request, 'user/index.html', {'message': "Payment successful, Check Booking Details"})
    


class booking(TemplateView):
    template_name = 'user/view_booking.html'
    def get_context_data(self, **kwargs):
        context = super(booking,self).get_context_data(**kwargs)
        user=user_register.objects.get(user_id=self.request.user.id)
        cart = Cart.objects.filter(status='paid', user_id=user.id)

        context['cart'] = cart
        return context
    
    
class cancel(View):
    def dispatch(self,request,*args,**kwargs):
        id = request.GET['id']
        Cart.objects.get(id=id).delete()
        
        return render(request,'user/index.html',{'message':"Product Canceled, Amount will Refund within 24 hours."})
    

class feed_back(TemplateView):
    template_name='user/feedback.html'
    def get_context_data(self, **kwargs):
        context = super(feed_back,self).get_context_data(**kwargs)
        ct = Cart.objects.filter(status='paid',track = "Order Delivered")

        context['fe'] = ct
        return context
    
    def post(self , request,*args,**kwargs):
        user = User.objects.get(pk=self.request.user.id)
        work= self.request.GET['id']
        feed= request.POST['feedback']
        
        fee =feedback()
        fee.user = user
        fee.cart_id = work
        fee.feedback = feed
        fee.save()

        return render(request, 'user/feedback.html', {'message':"successfully Submit Your Feedback"})
    

    # def get_context_data(self, **kwargs):
    #     context = super(addrating,self).get_context_data(**kwargs)
    #     id=self.request.user.id
    #     r = Cart.objects.filter(payment='paid', user_id=id)

    #     context['r'] = r
    #     return context
    
    # def post(self , request,*args,**kwargs):
    #     user = user_register.objects.get(user_id=self.request.user.id)
    #     ra= request.POST['rate']
        
    #     fee =rating()
    #     fee.user = user
    #     fee.rating = ra
    #     fee.save()

    #     return render(request, 'user/add_rating.html', {'message':"successfully Submit Your Feedback"})
class addrating(TemplateView):
    template_name='user/add_rating.html'   
    def get_context_data(self, **kwargs):
        context = super(addrating,self).get_context_data(**kwargs)
        ct = Cart.objects.filter(status='paid',track = "Order Delivered")

        context['fe'] = ct
        return context
    
    def post(self , request,*args,**kwargs):
        user = User.objects.get(pk=self.request.user.id)
        work= self.request.GET['id']
        rating= request.POST['rating']
        
        rat =ratings()
        rat.user = user
        rat.cart_id = work
        rat.rating = rating
        rat.save()

        return render(request, 'user/feedback.html', {'message':"successfully Submit Your Ratings"})
    

class view_track(TemplateView):
  template_name = 'user/view_track.html'
  def get_context_data(self, **kwargs):
          context = super(view_track,self).get_context_data(**kwargs)
          user=user_register.objects.get(user_id=self.request.user.id)
          ct = Cart.objects.filter(status='paid', user_id=user.id)

          context['ct'] = ct
          return context   

# class add_ratings(TemplateView):
#     template_name='user/add_rating.html'
#     def get_context_data(self, **kwargs):
#         context = super(add_ratings,self).get_context_data(**kwargs)
#         # id = self.request.GET['id']
#         id=self.request.user.id

#         ap = assign_agent.objects.filter(id=id)
        
#         context['ap'] = ap
#         return context
    
#     def post(self , request,*args,**kwargs):
#         cr=request.POST['id2']
#         user = user_register.objects.get(user_id=self.request.user.id)
#         agent= request.POST['id']
#         re= request.POST['rating']
        
#         fee =rating()
#         fee.user = user
#         fee.cart_id = cr
#         fee.agent_id = agent
#         fee.rating = re
#         fee.save()

#         return render(request, 'user/index.html', {'message':"successfully Add Review"})
    

class appointments(TemplateView):
    template_name = 'user/appointment.html'


    def get_context_data(self, **kwargs):
     context = super(appointments,self).get_context_data(**kwargs)
     st = staff_register.objects.all()
     context['st'] = st
     return context
    

    
    def post(self, request, *args, **kwargs):
        user=User.objects.get(id=self.request.user.id) 

        name = request.POST['name']
        address = request.POST['address']
        email = request.POST['email']
        phone = request.POST['mobile']
        dat = request.POST['adate']
        tim = request.POST['atime']
        subject=request.POST['subject']
        description=request.POST['description']
        staff = request.POST['staff']

        reg = appointment_staff()
        reg.user = user
        reg.name = name
        reg.email = email
        reg.address = address
        reg.mobile = phone
        reg.date = dat
        reg.time = tim

        reg.subject=subject
        reg.description=description
        reg.staff_id = staff
        reg.status="not approved"
        reg.save()


        return render(request,'user/index.html', {'message':" Appointment Successfull"})
    

class View_Acceptappoint(TemplateView):
    template_name = 'user/view_acceptappointment.html'
    def get_context_data(self, **kwargs):
        context = super(View_Acceptappoint,self).get_context_data(**kwargs)
    
        acc = appointment_staff.objects.filter(status="approval")

        context['acc'] = acc
        return context
    

    