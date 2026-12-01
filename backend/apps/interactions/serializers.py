from rest_framework import serializers
from .models import (
    ReviewLike,
    ReviewBookmark,
    ReviewComment,
    ReviewReport,
)


class ReviewLikeSerializer(serializers.ModelSerializer):
    """
    리뷰 좋아요 Serializer
    """

    class Meta:
        model = ReviewLike
        fields = [
            "id",
            "user",
            "review",
            "created_at",
        ]


class ReviewBookmarkSerializer(serializers.ModelSerializer):
    """
    리뷰 북마크 Serializer
    """

    class Meta:
        model = ReviewBookmark
        fields = [
            "id",
            "user",
            "review",
            "created_at",
        ]


class ReviewCommentSerializer(serializers.ModelSerializer):
    """
    리뷰 댓글 Serializer
    """

    class Meta:
        model = ReviewComment
        fields = [
            "id",
            "user",
            "review",
            "content",
            "created_at",
        ]


class ReviewReportSerializer(serializers.ModelSerializer):
    """
    리뷰 신고 Serializer
    """

    class Meta:
        model = ReviewReport
        fields = [
            "id",
            "user",
            "review",
            "reason",
            "created_at",
        ]
