from django.db import models
from PIL import Image
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from app import settings


# phone_validator = RegexValidator(
#     regex=r'^\+7\s?\(?\d{3}\)?\s?\d{3}[-\s]?\d{2}[-\s]?\d{2}$',
#     message="Номер должен быть в формате +X (XXX) XXX XX-XX"
# )



class Customer(AbstractUser):
    # user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE)
    # username = models.CharField(max_length=200, null=True, blank=True)
    email = models.EmailField(max_length=80, null=True, blank=True, help_text='user@example.com')
    device = models.CharField(max_length=200, null=True, blank=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True, unique=True, help_text='Введите номер телефона')
    # адрес
 


    # USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    

    def __str__(self):
        if self.username:
            name = self.username
        else:
            name = self.device or 'ХакерАноним'
        return str(name)

# class Customer(models.Model):
#     user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
#     username = models.CharField(max_length=200, null=True, blank=True)
#     email = models.EmailField(max_length=80, null=True, blank=True, help_text='user@example.com')
#     device = models.CharField(max_length=200, null=True, blank=True)
#     phone_number = models.CharField(max_length=15, validators=[phone_validator], null=True, blank=True, unique=True, help_text='Введите номер телефона')
    

#     USERNAME_FIELD = 'username'
#     REQUIRED_FIELDS = ['email']
    

#     def __str__(self):
#         if self.username:
#             name = self.username
#         else:
#             name = self.device
#         return str(name)
    


class PizzaModel(models.Model):
    CATEGORY_CHOICES = [
        ('pizza', 'Пиццы'),
        ('drink', 'Напитки'),
        ('dessert', 'Десерты'),
        ('snack', 'Закуски'),
    ]
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='None')
    image = models.ImageField(upload_to='images/', default='/static/для фона.png')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=5, decimal_places=2)



    def __str__(self):
        return self.name


class CartItem(models.Model):
    product = models.ForeignKey(PizzaModel, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, related_name='user_cart_items')
    session_key = models.CharField(max_length=40, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'


class Reviews(models.Model):
    review = models.TextField()
    username = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.username} x {self.date}'

# Create your models here.
