from django.db import models
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal
from config.settings import AUTH_USER_MODEL

# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self, username, password=None, **kwargs):
        if not username:
            raise ValueError("Username must be filled!")
        user = self.model(username=username, **kwargs)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, username, password=None, **kwargs):
        kwargs.setdefault("is_staff", True)
        kwargs.setdefault("is_superuser", True)
        
        if kwargs.get("is_staff") is not True:
            raise ValueError("Superuser must be True")
        if kwargs.get("is_superuser") is not True:
            raise ValueError("is_superuser must be True")
        return self.create_user(username=username, password=password, **kwargs)
    
class User(AbstractUser):
    country_choices = [
        ("Uzbekistan", "Uzbekistan"),
        ("Kazakhstan", "Kazakhstan"),
        ("Kyrgyzstan", "Kyrgyzstan"),
        ("Tajikistan", "Tajikistan")
    ]
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField()
    phone = models.CharField()
    country = models.CharField(max_length=30, choices=country_choices, default="Uzbekistan")
    
    objects = UserManager()
    
    REQUIRED_FIELDS = []   
    
    def __str__(self):
        return self.first_name 

class Category(models.Model):
    title = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to="images/categories/", blank=True, null=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"

class Product(models.Model):
    quality_choices = [
        ("Organic","Organic"),
        ("Non-GMO","Non-GMO"),
        ("Locally Grown","Locally Grown"),
        ("Pesticide-Free","Pesticide-Free"),
        ("Sustainably Farmed","Sustainably Farmed")
    ]
    name = models.CharField(max_length=200)
    description = models.TextField(default="No description")
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )
    price = models.DecimalField(max_digits=8, decimal_places=2)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    weight = models.PositiveIntegerField(default=10)
    origin_country = models.CharField(max_length=15)
    quality = models.CharField(max_length=30, choices=quality_choices, default="Organic")
    image = models.ImageField(upload_to="images/products/", blank=True, null=True)
    
    is_organic = models.BooleanField(default=False)
    is_fresh = models.BooleanField(default=False)
    is_on_sale = models.BooleanField(default=False)
    is_discounted = models.BooleanField(default=False)
    is_expired = models.BooleanField(default=False)
    is_best_seller = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name
    
class Contact(models.Model):
    name = models.CharField(max_length=15)
    email = models.EmailField()
    message = models.TextField()
    
    def __str__(self):
        return self.name
    
class Like(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

class Basket(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def get_total_sale(self):
        if self.product.sale_price:
            return self.product.sale_price * self.quantity
        return self.product.price * self.quantity
    
    def get_total_price(self):
        if self.product.price:
            return self.product.price * self.quantity
        return 0
    
    def __str__(self):
        return self.product.name
    
class Comment(models.Model):
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(AUTH_USER_MODEL, on_delete=models.CASCADE)
    detail_page = models.ForeignKey(Product, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.user.first_name