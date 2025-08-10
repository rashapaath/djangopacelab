from django.urls import path
from . import views

urlpatterns = [
    path('blogs/', views.BlogListView.as_view(), name='blog-list'),
    path('blogs/<uuid:id>/', views.BlogDetailView.as_view(), name='blog-detail'),
    path('blogs/create/', views.BlogCreateView.as_view(), name='blog-create'),
    path('blogs/<uuid:id>/update/', views.BlogUpdateView.as_view(), name='blog-update'),
    path('blogs/<uuid:id>/delete/', views.BlogDeleteView.as_view(), name='blog-delete'),
    path('blogs/<uuid:id>/like/', views.like_blog, name='blog-like'),
    path('blogs/<uuid:id>/stats/', views.get_blog_stats, name='blog-stats'),
    path('blogs/user/<int:user_id>/', views.UserBlogListView.as_view(), name='user-blogs'),
    path('blogs/my/', views.MyBlogListView.as_view(), name='my-blogs'),
] 