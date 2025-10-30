from rest_framework import serializers
from book.models import Book
from users.serializers import MainUserSerializer


class BookSerializer(serializers.ModelSerializer):

    author = MainUserSerializer(read_only=True)

    class Meta:
        model = Book
        fields = ['name', 'pages', 'price', 'genre', 'score', "author"]

