from .models import CartItem
from django.contrib.auth.models import AbstractUser, UserManager


# # class CustomUserManager(UserManager):
     

# def filter_user_carts(request, products=None):
#     '''
#     Вовзращает user или сессионный ключ в отлиии от типа входа на сайт
#     '''
#     if not request.session.session_key: # если нет ключа сессии
#             request.session['init'] = True
#             request.session.modified = True
#             request.session.create()
#             request.session.save()
#             return CartItem.objects.filter(session_key=session_key)
    
#     else:
#         session_key = request.session.session_key
#         return CartItem.objects.filter(session_key=session_key)
#         # cart_items = CartItem.objects.filter(session_key=session_key)


# def get_user_carts(request, products=None):
#     '''
#     Вовзращает user или сессионный ключ в отлиии от типа входа на сайт
#     '''
#     if not request.session.session_key: # если нет ключа сессии
#             request.session['init'] = True
#             request.session.modified = True
#             request.session.create()
#             request.session.save()
#             return CartItem.objects.get_or_create(
#             product=products, 
#             session_key=session_key)
    
#     else:
#         session_key = request.session.session_key
#         return CartItem.objects.get_or_create(
#             product=products, 
#             session_key=session_key)
#         # cart_items = CartItem.objects.filter(session_key=session_key)


def filter_user_carts(request, products=None):
    if request.user.is_authenticated:
        return CartItem.objects.filter(user=request.user)
    else:
        if not request.session.session_key:
            request.session['init'] = True  # важно записать хоть что-то
        session_key = request.session.session_key
        return CartItem.objects.filter(session_key=session_key)

def get_user_carts(request, products=None):
    if request.user.is_authenticated:
        return CartItem.objects.get_or_create(
            product=products,
            user=request.user
        )
    else:
        if not request.session.session_key:
            request.session['init'] = True  # создать сессию
        session_key = request.session.session_key
        return CartItem.objects.get_or_create(
            product=products,
            session_key=session_key
        )
