from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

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
