from rest_framework import serializers
from .models import Book, Review

class BookSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = '__all__'
        
class ReviewSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Review
        fields = '__all__'
        
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 to 5")
        
        return value 
    
    def validated_comment(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError(
                "Comment cannot be empty")
            
        return value

class BookDetailSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'genre', 'publication_year', 'reviews']