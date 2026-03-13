from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import *

router = DefaultRouter()

router.register('products', ProductViewSet)
router.register('dealers', DealerViewSet)
router.register('inventory', InventoryViewSet)
router.register('orders', OrderViewSet)

urlpatterns = [
    path('',dashboard,name='dashboard'),
]
urlpatterns+=router.urls