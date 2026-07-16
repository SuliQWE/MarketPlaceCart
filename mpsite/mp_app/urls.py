from .views import CartViewSet,CartItemViewSet
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register('cart', CartViewSet)
router.register('cart_item', CartItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]