from rest_framework import serializers
from .models import Review, ReviewImage, ReviewAI


class ReviewImageSerializer(serializers.ModelSerializer):
    """
    리뷰 이미지 출력용 Serializer
    """

    class Meta:
        model = ReviewImage
        fields = [
            "id",
            "image",
            "created_at",
        ]


class ReviewAISerializer(serializers.ModelSerializer):
    """
    리뷰 AI 분석 결과 Serializer
    """

    class Meta:
        model = ReviewAI
        fields = [
            "sentiment",
            "confidence",
            "keywords",
        ]


class ReviewSerializer(serializers.ModelSerializer):
    """
    Review CRUD + 관계 데이터 Serializer
    """

    images = ReviewImageSerializer(
        many=True,
        read_only=True
    )

    ai_result = ReviewAISerializer(
        read_only=True
    )

    class Meta:
        model = Review
        fields = [
            "id",
            "user",
            "product",
            "content",
            "rating",
            "is_public",
            "images",
            "ai_result",
            "created_at",
            "updated_at",
        ]
