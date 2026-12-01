from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import (
    ReviewLike,
    ReviewBookmark,
    ReviewComment,
    ReviewReport,
)
from .serializers import (
    ReviewLikeSerializer,
    ReviewBookmarkSerializer,
    ReviewCommentSerializer,
    ReviewReportSerializer,
)


class ReviewLikeViewSet(ViewSet):
    """
    리뷰 좋아요 API
    """

    def list(self, request):
        likes = ReviewLike.objects.all()
        serializer = ReviewLikeSerializer(likes, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReviewLikeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class ReviewBookmarkViewSet(ViewSet):
    """
    리뷰 북마크 API
    """

    def list(self, request):
        bookmarks = ReviewBookmark.objects.all()
        serializer = ReviewBookmarkSerializer(bookmarks, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReviewBookmarkSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class ReviewCommentViewSet(ViewSet):
    """
    리뷰 댓글 API
    """

    def list(self, request):
        comments = ReviewComment.objects.all()
        serializer = ReviewCommentSerializer(comments, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReviewCommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class ReviewReportViewSet(ViewSet):
    """
    리뷰 신고 API
    """

    def list(self, request):
        reports = ReviewReport.objects.all()
        serializer = ReviewReportSerializer(reports, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReviewReportSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
