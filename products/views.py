from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Product
from .serializers import ProductSerializer
from .permissions import IsManager


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]

        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsManager()]

        return [AllowAny()]