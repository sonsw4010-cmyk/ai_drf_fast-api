from django.shortcuts import get_object_or_404
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from .models import Product
from .serializers import ProductSerializer


class ProductPagination(PageNumberPagination):
    """
    페이지네이션 설정

    - 기본 페이지 크기: 6
    - 클라이언트에서 page_size 조정 가능
    - 최대 20개까지 허용
    """
    page_size = 6
    page_size_query_param = "page_size"
    max_page_size = 20


class ProductViewSet(ViewSet):
    """
    Product CRUD API

    - list     : 상품 목록 조회 (GET /products/)
    - retrieve : 상품 상세 조회 (GET /products/{id}/)
    - create   : 상품 생성 (POST /products/)
    - update   : 상품 수정 (PUT /products/{id}/)
    - destroy  : 상품 삭제 (DELETE /products/{id}/)
    """

    def list(self, request):
        queryset = Product.objects.all().order_by("-id")
        paginator = ProductPagination()
        page = paginator.paginate_queryset(queryset, request)
        serializer = ProductSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def retrieve(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def create(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return Response({"message": "deleted"}, status=status.HTTP_204_NO_CONTENT)
