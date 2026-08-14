from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class UserType(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    type = models.CharField(max_length=50)
    
   
 
class user_register(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    mobile =models.CharField(max_length=100,null=True)
    address =models.CharField(max_length=100,null=True)
 
    

class staff_register(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    mobile =models.CharField(max_length=100,null=True)
    address =models.CharField(max_length=100,null=True)




class Add_Products(models.Model):
    product_name =models.CharField(max_length=100,null=True)
    rate =models.CharField(max_length=100,null=True)
    category =models.CharField(max_length=100,null=True)
    status=models.CharField(max_length=100,null=True)
    description =models.CharField(max_length=100,null=True)
    quantity =models.CharField(max_length=100,null=True)

    product_image= models.ImageField(upload_to='media/', null=True)


class Add_address(models.Model):
    #user = models.ForeignKey(user_register, on_delete=models.CASCADE, null=True)
    name =models.CharField(max_length=100,null=True)
    phone =models.CharField(max_length=100,null=True)
    housename =models.CharField(max_length=100,null=True)
    areaname=models.CharField(max_length=100,null=True)
    pincode =models.CharField(max_length=100,null=True)
    city =models.CharField(max_length=100,null=True)

class Booking(models.Model):
    user = models.ForeignKey(user_register, on_delete=models.CASCADE, null=True)
    status = models.CharField(max_length=50, null=True)
    total = models.CharField(max_length=100, null=True)
    date =models.DateField(max_length=100, null=True)


class Cart(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, null=True, related_name='cart_items')

    user = models.ForeignKey(user_register, on_delete=models.CASCADE, null=True)
    product = models.ForeignKey(Add_Products, on_delete=models.CASCADE, null=True)
    quantity = models.IntegerField(null=True)
    total = models.CharField(max_length=100,null=True)
    status = models.CharField(max_length=100,null=True)
    track = models.CharField(max_length=50,null=True)
    date=models.DateField(null=True)


class feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, null=True)
    feedback = models.CharField(max_length=50,null=True)
    

class ratings(models.Model):
    rating = models.CharField(max_length=50,null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, null=True)

class appointment_staff(models.Model):
    staff=models.ForeignKey(staff_register, on_delete=models.CASCADE,null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100,null=True)
    mobile =models.CharField(max_length=100,null=True)
    email = models.CharField(max_length=100,null=True)
    date = models.CharField(max_length=100,null=True)
    time = models.CharField(max_length=100,null=True)
    address = models.CharField(max_length=100,null=True)
    subject=models.CharField(max_length=100,null=True)
    description=models.CharField(max_length=500,null=True)
    status= models.CharField(max_length=100,null=True)
