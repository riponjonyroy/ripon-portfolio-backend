from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny
from .models import Category, Tag, Post
from .serializers import CategorySerializer, TagSerializer, PostListSerializer, PostDetailSerializer


class CategoryViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class TagViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [AllowAny]


class PostViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    """
    List: returns published posts only.
    Detail: lookup by slug (published or not — admin may preview).
    """
    permission_classes = [AllowAny]

    def get_queryset(self):
        if self.action == 'list':
            return Post.objects.filter(published=True).select_related('category').prefetch_related('tags')
        return Post.objects.all().select_related('category').prefetch_related('tags')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return PostDetailSerializer
        return PostListSerializer

    def get_object(self):
        """Allow lookup by slug instead of pk."""
        queryset = self.get_queryset()
        slug = self.kwargs.get(self.lookup_field)
        # Try slug first, fall back to pk
        try:
            obj = queryset.get(slug=slug)
        except Post.DoesNotExist:
            obj = queryset.get(pk=slug)
        self.check_object_permissions(self.request, obj)
        return obj
