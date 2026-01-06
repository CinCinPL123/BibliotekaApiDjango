from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet, BookViewSet, CopyViewSet, index, serve_main_js

router = DefaultRouter(trailing_slash=False)
router.register(r'authors', AuthorViewSet)
router.register(r'books', BookViewSet)
router.register(r'copies', CopyViewSet)

urlpatterns = [
    path('', index, name='index'),
    path('index.html', index, name='index_html'),
    path('main.js', serve_main_js, name='main_js'),
    path('', include(router.urls)),
]
