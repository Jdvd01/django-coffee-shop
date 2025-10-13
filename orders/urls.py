from django.urls import path

from .views import (
    CreateOrderProductView,
    MyOrderView,
    OrderAPIView,
    OrderProductAPIView,
)

urlpatterns = [
    path("my-order/", MyOrderView.as_view(), name="my_order"),
    path("add-product/", CreateOrderProductView.as_view(), name="add_product"),
    path("api/", OrderAPIView.as_view(), name="get_order"),
    path("add-product-api/", OrderProductAPIView.as_view(), name="add_product_api"),
]
