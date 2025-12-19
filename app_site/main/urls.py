from django.template.context_processors import static
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


from django.conf.urls import handler404

handler404 = views.page_fallt
# D:\Djano доделанный\app_site\main\templates\main\index.html
urlpatterns = [
    path('', views.index),
    path('about.html', views.about),
    path('menu', views.list_pizzas),
    path('index.html', views.index, name='index'),
    path('contacts.html', views.contacts, name='contacts'),
    path('basket.html', views.view_cart, name='basket'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('reduce/<int:product_id>/', views.reduce_quantity, name='reduce_quantity'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('review.html/', views.review, name='review'),
    path('review/add', views.AddReview.as_view(), name='add'),
    path('signup.html', views.sign_up, name='sign_up'),
    path('profile.html', views.profile, name='profile'),
    path('logout', views.logout_session, name='logout')
    # path('login.html', views.login, name='login')
]




if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)