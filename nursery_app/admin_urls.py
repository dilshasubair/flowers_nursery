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
from django.urls import path
from nursery_app.admin_views import IndexView, View_appoint, View_feedback, View_rate, Viewtrack, view_products,View_Booking, view_staff,view_report


urlpatterns = [ 
    path('', IndexView.as_view()),
    path('view_products',view_products.as_view()),
    path('booking',View_Booking.as_view()),
    path('view_staff',view_staff.as_view()),
    path('View_appoint',View_appoint.as_view()),
    path('View_feedback',View_feedback.as_view()),
    path('Viewtrack',Viewtrack.as_view()),
    path('view_rate',View_rate.as_view()),
    path('View_report',view_report.as_view()),


 ]

def urls():
    return urlpatterns, 'admin', 'admin'