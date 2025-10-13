from rest_framework.serializers import ModelSerializer

from coffee_shop.serializers import UserSerializer
from products.serializers import ProductSerializer
from .models import Order, OrderProduct


class OrderProductSerializer(ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderProduct
        fields = [
            "product",
            "quantity",
        ]


class OrderSerializer(ModelSerializer):
    order = OrderProductSerializer(many=True, read_only=True)
    user = UserSerializer(read_only=True)

    class Meta:
        model = Order
        fields = [
            "user",
            "order_date",
            "order",
        ]
