from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<int:year>/', views.blog_year, name='blog_year'),
    path('blog/<int:year>/<int:month>/', views.blog_month, name='blog_month'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),

    path('books/', views.book_list, name='book_list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('book/<int:book_id>/update/', views.book_update, name='book_update'),
    path('book/<int:book_id>/delete/', views.book_delete, name='book_delete'),
]from django.urls import path
from . import views

urlpatterns = [
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<int:year>/', views.blog_year, name='blog_year'),
    path('blog/<int:year>/<int:month>/', views.blog_month, name='blog_month'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),

    path('books/', views.book_list, name='book_list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('book/<int:book_id>/update/', views.book_update, name='book_update'),
    path('book/<int:book_id>/delete/', views.book_delete, name='book_delete'),
]
