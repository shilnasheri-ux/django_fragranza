# from django.db import models
# from datetime import timedelta

# class Signup(models.Model):
#     username = models.CharField(max_length=100)
#     email = models.EmailField()
#     password = models.CharField(max_length=100)

#     def __str__(self):
#         return self.username
    

# class Order(models.Model):
#     product_name = models.CharField(max_length=200)
#     customer_name = models.CharField(max_length=200)
#     address = models.TextField()
#     phone = models.CharField(max_length=15)
#     order_date = models.DateTimeField(auto_now_add=True)
    
#     def estimated_delivery(self):
#         return self.order_date + timedelta(days=5)

#     def __str__(self):
#         return self.product_name


from django.db import models
from datetime import timedelta


class Signup(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Order(models.Model):
    product_name = models.CharField(max_length=200)
    customer_name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    order_date = models.DateTimeField(auto_now_add=True)

    def estimated_delivery(self):
        return self.order_date + timedelta(days=5)

    def __str__(self):
        return self.product_name


class CartItem(models.Model):
    """Stores one product added to the cart (session-scoped via session_key)."""
    session_key  = models.CharField(max_length=40)          # ties cart to browser session
    product_name = models.CharField(max_length=200)
    product_image = models.CharField(max_length=300)        # relative static path
    price        = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity     = models.PositiveIntegerField(default=1)
    added_at     = models.DateTimeField(auto_now_add=True)

    def discount_percent(self):
        if self.original_price > 0:
            return int((1 - self.price / self.original_price) * 100)
        return 0

    def subtotal(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.product_name} (x{self.quantity})"