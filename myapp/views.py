from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Order, CartItem

def signup(request):
    if request.method == "POST":
        username         = request.POST.get('username')
        email            = request.POST.get('email')
        password         = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'signup.html', {'error': 'Passwords do not match'})
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user     = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        return render(request, 'login.html', {'error': 'Invalid username or password'})
    return render(request, 'login.html')



def index(request):    
    return render(request, 'index.html')

def product(request):  
    return render(request, 'product.html')

def about(request):    
    return render(request, 'about.html')

def purchase(request): 
    return render(request, 'purchase.html')

def success(request):  
    return render(request, 'success.html')



def _session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def add_to_cart(request):
    if request.method == "POST":
        sk = _session_key(request)
        product_name = request.POST.get('product_name', '')
        product_image  = request.POST.get('product_image', '')
        price = request.POST.get('price', 0)
        original_price = request.POST.get('original_price', 0)

        existing = CartItem.objects.filter(session_key=sk, product_name=product_name).first()
        if existing:
            existing.quantity += 1
            existing.save()
        else:
            CartItem.objects.create(
                session_key=sk,
                product_name=product_name,
                product_image=product_image,
                price=price,
                original_price=original_price,
            )
    return redirect('cart')


def cart(request):
    sk = _session_key(request)
    items = CartItem.objects.filter(session_key=sk).order_by('added_at')

    total_price = sum(item.price * item.quantity for item in items)
    total_original = sum(item.original_price * item.quantity for item in items)
    total_discount = total_original - total_price
    item_count = sum(item.quantity for item in items)

    return render(request, 'cart.html', {
        'items':          items,
        'total_price':    total_price,
        'total_original': total_original,
        'total_discount': total_discount,
        'item_count':     item_count,
    })


def remove_from_cart(request, item_id):
    """Remove one CartItem belonging to this session."""
    sk   = _session_key(request)
    item = get_object_or_404(CartItem, id=item_id, session_key=sk)
    item.delete()
    return redirect('cart')



def payment(request):
    order_id = request.session.get('order_id')
    order = None
    if order_id:
        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            pass

    if request.method == "POST":
        if order:
            order.save()
        else:
            return redirect('add_address')
        return redirect('success')

    return render(request, 'payment.html', {'order': order})


def add_address(request):
    order_id = request.session.get('order_id')
    order = None
    if order_id:
        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            pass

    if request.method == "POST":
        name    = request.POST.get("customer_name", "").strip()
        address = request.POST.get("address", "").strip()
        phone   = request.POST.get("phone", "").strip()

        if order:
            order.customer_name = name
            order.address = address
            order.phone = phone
            order.save()
        else:
            order = Order.objects.create(
                product_name="Autograph Perfume",
                customer_name=name,
                address=address,
                phone=phone,
            )
            request.session['order_id'] = order.id

        return redirect('payment')

    return render(request, 'address.html', {'order': order})


def track_order(request):
    order_id = request.session.get('order_id')
    order = None
    delivery_date = None
    if order_id:
        try:
            order = Order.objects.get(id=order_id)
            delivery_date = order.estimated_delivery()
        except Order.DoesNotExist:
            pass
    return render(request, 'track.html', {'order': order, 'delivery_date': delivery_date})