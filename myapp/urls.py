from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('index', views.index, name='index'),
    path('product/',views.product,name='product'),
    path('cart/',views.cart,name='cart'),
    path('purchase/',views.purchase,name='purchase'),
    path('payment/',views.payment, name='payment'),
    path('add-to-cart/',views.add_to_cart,name='add_to_cart'),
    path('add-address/',views.add_address,name='add_address'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('success/', views.success, name="success"),
    path('about/', views.about, name='about'),
    path('track/', views.track_order, name='track'),
    
]
