from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import OrderForm, ContactForm
from .models import Order

def home(request):
    return render(request, "shop/home.html")   # homepage

def place_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user   # logged-in user
            order.save()

            # send confirmation email
            subject = f"Order Confirmation - {order.order_id}"
            message = f"""
Hello {order.user.username},

Thank you for your order!

Order ID: {order.order_id}
Total Amount: ₹{order.total_amount}

We will process your order shortly.
"""
            send_mail(subject, message, settings.EMAIL_HOST_USER, [order.user.email])

            return render(request, "shop/order_success.html", {"order": order})
    else:
        form = OrderForm()
    return render(request, "shop/place_order.html", {"form": form})

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = f"Customer Query from {form.cleaned_data['name']}"
            message = form.cleaned_data["message"]
            sender = form.cleaned_data["email"]

            send_mail(subject, message, sender, [settings.ADMIN_EMAIL])
            return render(request, "shop/thanks.html")
    else:
        form = ContactForm()
    return render(request, "shop/contact.html", {"form": form})
