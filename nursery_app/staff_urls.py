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
from nursery_app.staff_views import Addtrack, IndexView, View_feedback, View_rate, appointmnt_view, product_add, View_Booking,product_reject, track, user_approve, user_reject, view_products



urlpatterns = [ 
    path('', IndexView.as_view()),
    path('product_add',product_add.as_view()),
    path('view_products',view_products.as_view()),
    path('product_reject',product_reject.as_view()),
    path('booking',View_Booking.as_view()),
    path('track',track.as_view()),
    path('Addtrack',Addtrack.as_view()),
    path('View_feedback',View_feedback.as_view()),
    path('appointmnt_view',appointmnt_view.as_view()),
    path('approve',user_approve.as_view()),
    path('reject,',user_reject.as_view()),
    path('view_rate',View_rate.as_view()),

]
def urls():
    return urlpatterns, 'staff', 'staff'
