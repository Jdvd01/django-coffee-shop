from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import ProductSerializer
from .forms import ProductForm

from .models import Product


class ProductListView(TemplateView):
    template_name = "products/products_list.html"

    def get_context_data(self, **kwargs):
        products = Product.objects.all()

        return {
            "products_list": products,
        }


class ProductFormView(FormView):
    template_name = "products/add_products.html"
    form_class = ProductForm
    success_url = reverse_lazy("list_product")

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class ProductListAPI(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        print(serializer)
        return Response(serializer.data)
