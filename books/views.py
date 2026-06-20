from rest_framework.viewsets import ModelViewSet
from .models import Book, Review
from .serializers import BookDetailSerializer, ReviewSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookDetailSerializer
    
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'author', 'genre']
    ordering_fields = ['publication_year', 'created_at']
    
class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        queryset = Review.objects.all()
        
        book_id = self.request.query_params.get('book')
        
        if book_id:
            queryset = queryset.filter(book_id=book_id)
            
        return queryset
