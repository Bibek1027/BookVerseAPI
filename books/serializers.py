from rest_framework import serializers
from .models import Book, Review

class BookSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = '__all__'
        
class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    book_title = serializers.CharField(source='book.title', read_only=True)

    class Meta:
        model = Review
        fields = [
            'id',
            'book',
            'book_title',
            'user',
            'username',
            'rating',
            'comment',
            'created_at'
        ]

        read_only_fields = [
            'user',
            'created_at',
            'username',
            'book_title'
        ]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5"
            )

        return value

    def validate_comment(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError(
                "Comment cannot be empty"
            )

        return value
    
    def validate(self, data):
        user = self.context['request'].user
        book = data['book']
        
        if self.instance is None and Review.objects.filter(user=user, book=book).exists():
            raise serializers.ValidationError(
                "You have already reviewed this book!"
            )
        
        return data

class BookDetailSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'genre', 'publication_year', 'reviews']