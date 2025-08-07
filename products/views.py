from rest_framework import generics
from .models import Product, ProductCategory
from .serializers import ProductSerializer, ProductCategorySerializer

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.select_related('category').all()
    serializer_class = ProductSerializer


class CategoryListView(generics.ListAPIView):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
