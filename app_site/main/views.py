from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.messages.storage import session
from django.shortcuts import render, redirect
from django.views.generic.base import View

from .models import PizzaModel, CartItem, Reviews, Customer
from .forms import ImageForm, ReviewForm, SignUp
from django.http import JsonResponse, Http404
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from django.core.cache import cache
from main.utils import get_user_carts, filter_user_carts




def index(request):
    pizzas = PizzaModel.objects.filter(category='pizza')
    drinks = PizzaModel.objects.filter(category='drink')  # здесь можно было бы сократить или создать функцию
    desserts = PizzaModel.objects.filter(category='dessert')
    snacks = PizzaModel.objects.filter(category='snack')
    categories = {c[0]: c[1] for c in PizzaModel.CATEGORY_CHOICES}
    return render(request, 'main/index.html', {'pizzas': pizzas, 'drinks': drinks, 'desserts': desserts, 'snacks': snacks, 'categories': categories})



def contacts(request):
    return render(request, 'main/contacts.html')

def about(request):
    return render(request, 'main/about.html')


def list_pizzas(request):
    pizzas = PizzaModel.objects.all()
    return render(request, 'main/list.html', {'pizzas': pizzas})

def upload_image(request):
    if request.method == 'POST':
        form = ImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['image']
            my_model = PizzaModel(image=image)
            my_model.save()
            return redirect('success')  # перенаправление на страницу успешной загрузки
    else:
        form = ImageForm()
    return render(request, 'upload_image.html', {'form': form})


def view_cart(request):
    cart_items = filter_user_carts(request)
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    items_and_prices = [(item, item.product.price * item.quantity) for item in cart_items]
    count = cart_items.count()

    return render(request, 'main/basket.html', {'cart_items': cart_items, 'total_price': total_price, 'items_and_prices': items_and_prices, 'count': count})


def add_to_cart(request, product_id):

    product = PizzaModel.objects.get(id=product_id)

    cart_item, created = get_user_carts(request, products=product)

    cart_item.quantity += 1
    cart_item.save()
    return redirect(request.META['HTTP_REFERER'])


def test_redis(request):
    try:
        cache.set("test", "OK", timeout=10)
        return HttpResponse(f"Redis работает! Значение: {cache.get('test')}")
    except Exception as e:
        return HttpResponse(f"Ошибка: {str(e)}", status=500)


def reduce_quantity(request, product_id):
    product = PizzaModel.objects.get(id=product_id)
    cart_item, created = get_user_carts(request, products=product)
    if cart_item.quantity != 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('basket')


def remove_from_cart(request, item_id):
    cart_item = CartItem.objects.get(id=item_id)
    cart_item.delete()
    return redirect('basket')


def review(request):
    reviews = Reviews.objects.all()
    return render(request, 'main/review.html', {'reviews': reviews})



class AddReview(View):
    def post(self, request):
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect(request.META['HTTP_REFERER'])
    

# class SignUpUser(View):
#     def post(self, request):
#         form = SignUp(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect(request.META['HTTP_REFERER'])
        
# class LogIn(View):
#     def post(self, request):
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect(request.META['HTTP_REFERER'])
def sign_up(request):

    if request.method == 'POST':
        form = SignUp(request.POST)
        print('Данные поста:    ', request.POST)

        session_key = request.session.session_key
        
        if form.is_valid():
            print('Все норм')
            user = form.save()
            login(request, user)

            if session_key:
                CartItem.objects.filter(session_key=session_key).update(user=user)

            return redirect('index.html')
        else:
            print('Какая-то ебатень', form.errors)
    else:
        form = SignUp()
    
    return render(request, 'main/signup.html', {'form': form})

# def logout(request):

#     if request.method == 'POST':
#         form = SignUp(request.POST)
#         print('Данные поста:    ', request.POST)
#         if form.is_valid():
#             print('Все норм')
#             user = form.save()
#             login(request, user)
#             return redirect('index.html')
#         else:
#             print('Какая-то ебатень', form.errors)
#     else:
#         form = SignUp()
    
#     return render(request, 'main/signup.html', {'form': form})

# def login(request):
#     form = LoginForm(data=request.POST or None)
#     if request.method == 'POST':
#         if form.is_valid():
#             username = form.cleaned_data['name']
#             password = form.cleaned_data['password']
#             email = form.cleaned_data['email']
#             phone_number = form.cleaned_datap['phone_number']
#             user = authenticate(username=username, password=password)
#             if user is not None:
#                 login(request, user)
#                 return redirect('main/index.html')
#     return render(request, 'main/login.html', {'form':form})

def page_fallt(request, exception):
    return render(request, 'main/404.html', status=404)



def profile(request):
    return render(request, 'main/profile.html')

def logout_session(request):
    user = request.user
    if user.is_authenticated:
        logout(request)
        return redirect('index.html')
