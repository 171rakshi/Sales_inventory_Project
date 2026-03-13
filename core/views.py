from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from core.models import *
from django.shortcuts import render

from .models import Product, Inventory, Dealer, Order
from .serializers import ProductSerializer, InventorySerializer, DealerSerializer, OrderSerializer


# Product APIs
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# Dealer APIs
class DealerViewSet(viewsets.ModelViewSet):
    queryset = Dealer.objects.all()
    serializer_class = DealerSerializer


# Inventory APIs
class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer


# Order APIs
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):

        order = self.get_object()

        if order.status != "Draft":
            return Response({"error": "Only draft orders can be confirmed"})

        with transaction.atomic():

            for item in order.items.all():

                inventory = Inventory.objects.get(product=item.product)

                if item.quantity > inventory.quantity:
                    return Response({
                        "error": f"Insufficient stock for {item.product.name}",
                        "available": inventory.quantity
                    })

                inventory.quantity -= item.quantity
                inventory.save()

        order.status = "Confirmed"
        order.save()

        return Response({"message": "Order confirmed"})


    @action(detail=True, methods=['post'])
    def deliver(self, request, pk=None):

        order = self.get_object()

        if order.status != "Confirmed":
            return Response({"error": "Only confirmed orders can be delivered"})

        order.status = "Delivered"
        order.save()

        return Response({"message": "Order delivered"})


def dashboard(request):
    if request.method == "POST":
        form_type = request.POST.get("form_type")

        if form_type == "product":
            name = request.POST.get("name")
            price = request.POST.get("price")
            sku = request.POST.get("sku")

            if name and price:   # avoid empty values
                Product.objects.create(
                    name=name,
                    sku=sku,
                    price=price
                )

    products=Product.objects.all()
    return render(request, "dashboard.html",{"products":products})
