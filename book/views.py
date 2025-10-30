from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, viewsets
from book.models import Book
from book.serializers import BookSerializer
from book.permissions import IsSuperUser
from book.pagination import ResultsSetPagination
from .permissions import IsOwnerOfBook
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from .models import Book
from .serializers import BookSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin


class BooksView(generics.ListCreateAPIView):

    queryset = Book.objects.all()
    serializer_class = BookSerializer
    pagination_class = ResultsSetPagination


class DeleteBooksView(generics.DestroyAPIView):
    permission_classes = [IsSuperUser]
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsOwnerOfBook]

    def get_queryset(self):
        if self.action == "list":
            return Book.objects.filter(owner=self.request.user)
        return Book.objects.all()

class BookListAPIView(generics.ListCreateAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsOwnerOfBook]

class BookListAPIView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.filter(author=self.request.user)

    def get_serializer(self, *args, **kwargs):
        requested_fields = self.request.query_params.get('fields')

        return self.serializer_class(*args, **kwargs)

class PublicBookViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class PrivateBookListAPIView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = BookSerializer

    def get_queryset(self):
        return Book.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BookListView(ListView):
    model = Book
    template_name = 'books/book_list'
    context_object_name = 'book_list'
    paginate_by = 10

class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail'
    context_object_name = 'book'


class MyBookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'books/my_books'
    context_object_name = 'my_books'
    paginate_by = 10

def get_queryset(self):
    return Book.objects.filter(user=self.request.user)