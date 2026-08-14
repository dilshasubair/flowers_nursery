"""talent_zone URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""organ_donation URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from nursery_app.user_views import IndexView, RejectcartView,AddDeliveryAddressView,View_Acceptappoint, addrating,appointments, checkout, product_detail_view,view_track, booking, cancel, feed_back, payments, view_Product, viewcart


urlpatterns = [ 
    path('', IndexView.as_view()),
    path('view_Product',view_Product.as_view()),
    path('products_detail_view',product_detail_view.as_view()),
    path('viewcart',viewcart.as_view()),
    path('check_out',checkout.as_view()),
    path('payment',payments.as_view()), 
    path('delete',RejectcartView.as_view()), 

    path('booking',booking.as_view()),
    path('cancel',cancel.as_view()),
    path('View_Track',view_track.as_view()),
    path('feedback',feed_back.as_view()),
    path('add_rating',addrating.as_view()),
    path('appointments', appointments.as_view()),
    path('view_acceptappoint',View_Acceptappoint.as_view()),
    path('add_delivery_address',AddDeliveryAddressView.as_view()),



 ]
def urls():
    return urlpatterns, 'user', 'user'
