from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Blog
from .serializers import (
    BlogSerializer, 
    BlogCreateSerializer, 
    BlogUpdateSerializer,
    BlogListSerializer
)


class BlogListView(generics.ListAPIView):
    serializer_class = BlogListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        queryset = Blog.objects.filter(status='published').select_related('author')
        
        # Search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search) |
                Q(author__username__icontains=search) |
                Q(tags__contains=[search])
            )
        
        # Filter by author
        author = self.request.query_params.get('author', None)
        if author:
            queryset = queryset.filter(author__username=author)
        
        # Filter by tags
        tags = self.request.query_params.get('tags', None)
        if tags:
            tag_list = [tag.strip() for tag in tags.split(',')]
            queryset = queryset.filter(tags__overlap=tag_list)
        
        return queryset


class BlogDetailView(generics.RetrieveAPIView):
    queryset = Blog.objects.filter(status='published')
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'id'
    
    def retrieve(self, request, *args, **kwargs):
        blog = self.get_object()
        blog.increment_views()
        serializer = self.get_serializer(blog)
        return Response(serializer.data)


class BlogCreateView(generics.CreateAPIView):
    serializer_class = BlogCreateSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class BlogUpdateView(generics.UpdateAPIView):
    serializer_class = BlogUpdateSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'
    
    def get_queryset(self):
        return Blog.objects.filter(author=self.request.user)


class BlogDeleteView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'
    
    def get_queryset(self):
        return Blog.objects.filter(author=self.request.user)


class UserBlogListView(generics.ListAPIView):
    serializer_class = BlogListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        user_id = self.kwargs.get('user_id')
        return Blog.objects.filter(
            author_id=user_id, 
            status='published'
        ).select_related('author')


class MyBlogListView(generics.ListAPIView):
    serializer_class = BlogListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Blog.objects.filter(author=self.request.user).select_related('author')


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    user = request.user
    
    if user in blog.likes.all():
        blog.likes.remove(user)
        message = 'Blog unliked'
    else:
        blog.likes.add(user)
        message = 'Blog liked'
    
    return Response({
        'message': message,
        'likes': [user.id for user in blog.likes.all()],
        'like_count': blog.like_count
    })


@api_view(['GET'])
@permission_classes([IsAuthenticatedOrReadOnly])
def get_blog_stats(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    
    return Response({
        'views': blog.views,
        'like_count': blog.like_count,
        'read_time': blog.read_time
    }) 