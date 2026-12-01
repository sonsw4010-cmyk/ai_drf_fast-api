from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Review
from .serializers import ReviewSerializer


class ReviewViewSet(ViewSet):
    """
    Review CRUD API

    - list     : 리뷰 목록 조회 (GET /reviews/)
    - retrieve : 리뷰 상세 조회 (GET /reviews/{id}/)
    - create   : 리뷰 생성 (POST /reviews/)
    - update   : 리뷰 수정 (PUT /reviews/{id}/)
    - destroy  : 리뷰 삭제 (DELETE /reviews/{id}/)
    """

    def list(self, request):
        reviews = Review.objects.all().order_by("-id")
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        review = get_object_or_404(Review, pk=pk)
        serializer = ReviewSerializer(review)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def update(self, request, pk=None):
        review = get_object_or_404(Review, pk=pk)
        serializer = ReviewSerializer(review, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors)

    def destroy(self, request, pk=None):
        review = get_object_or_404(Review, pk=pk)
        review.delete()
        return Response({"message": "deleted"})
