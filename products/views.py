from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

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

    def get(self, request, pk=None, format=None):
        id = pk

        if id is not None:
            try:
                single_product = Product.objects.get(id=id)
                serializer = ProductSerializer(single_product)
                return Response(serializer.data)
            except Exception as error:
                return Response(
                    {"msg": "Product Was not found"}, status=status.HTTP_404_NOT_FOUND
                )

        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Product Created"}, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
