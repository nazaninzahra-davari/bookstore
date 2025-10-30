from django.urls import path, include
from book.views import *
from django.urls import path
from book.views import BookListAPIView
from book.views import PublicBookViewSet, PrivateBookListAPIView

public_book_list = PublicBookViewSet.as_view({
    'get': 'list',
})

public_book_detail = PublicBookViewSet.as_view({
    'get': 'retrieve',
})

private_book_list = PrivateBookListAPIView.as_view({
    'get': 'list',
    'post': 'create',
})

private_book_detail = PrivateBookListAPIView.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

urlpatterns = [
    path('booook/set_password', BooksView.as_view(), name='books'),
    path('books/my/', BookListAPIView.as_view(), name='book-list-mine'),
    path('books/<int:pk>/', BookDetailAPIView.as_view(), name='book-detail'),
    path('books/public/', public_book_list, name='public-book-list'),
    path('books/public/<int:pk>/', public_book_detail, name='public-book-detail'),
    path('books/mine/', private_book_list, name='my-books-list'),
    path('books/mine/<int:pk>/', private_book_detail, name='my-books-detail'),

]
