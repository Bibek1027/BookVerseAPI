from rest_framework.viewsets import ModelViewSet
from .models import Book, Review
from .serializers import BookDetailSerializer, ReviewSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from .permissions import IsOwnerOrAdmin
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

@extend_schema(tags=['Books'])
class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookDetailSerializer
    
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'author', 'genre']
    ordering_fields = ['publication_year', 'created_at']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny]
            
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
            
        else:
            permission_classes = [IsAdminUser]
            
        return [permission() for permission in permission_classes]
    
    @action(detail=True, methods=['get'])
    def reviews(self, request, pk=None):
        
        book =self.get_object()
        reviews = book.reviews.all()
        
        serializer = ReviewSerializer(reviews, many=True)
        
        return Response(serializer.data)

@extend_schema(tags=['Reviews'])    
class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        queryset = Review.objects.all()
        
        book_id = self.request.query_params.get('book')
        
        if book_id:
            queryset = queryset.filter(book_id=book_id)
            
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny] 
           
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        
        else:
            permission_classes = [IsOwnerOrAdmin]
        
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_review(self, request):
        user = request.user
        reviews = Review.objects.filter(user=user)
        
        serializer = self.get_serializer(reviews, many=True)
        
        return Response({
            "message": "My reviews fetched successfully",
            "data": serializer.data
        })