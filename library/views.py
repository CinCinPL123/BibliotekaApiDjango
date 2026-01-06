from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Author, Book, Copy
from .serializers import AuthorSerializer, BookSerializer, CopySerializer
from django.shortcuts import render
from django.http import FileResponse, HttpResponse
import os
from django.conf import settings

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    def update(self, request, *args, **kwargs):
        super().update(request, *args, **kwargs)
        return Response(status=status.HTTP_204_NO_CONTENT)

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_queryset(self):
        queryset = Book.objects.all()
        author_id = self.request.query_params.get('authorId')
        if author_id is not None:
            queryset = queryset.filter(author_id=author_id)
        return queryset

    def update(self, request, *args, **kwargs):
        super().update(request, *args, **kwargs)
        return Response(status=status.HTTP_204_NO_CONTENT)

class CopyViewSet(viewsets.ModelViewSet):
    queryset = Copy.objects.all()
    serializer_class = CopySerializer

    def update(self, request, *args, **kwargs):
        super().update(request, *args, **kwargs)
        return Response(status=status.HTTP_204_NO_CONTENT)

def index(request):
    return render(request, 'index.html')

def serve_main_js(request):
    # Serve main.js directly from static file or specific path
    # Since we copied it to library/static/library/main.js
    file_path = os.path.join(settings.BASE_DIR, 'library', 'static', 'library', 'main.js')
    if os.path.exists(file_path):
        return FileResponse(open(file_path, 'rb'), content_type='application/javascript')
    return HttpResponse("File not found", status=404)
