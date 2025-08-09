from django.urls import path

from web.views import (
    SoftBlogDeleteView,
    BlogDeleteView,
    BlogListView,
    BlogView,
    PublishView,
    BlogCreateView,
)

urlpatterns = [
    path("", BlogListView.as_view(), name="home"),
    path("create/", BlogCreateView.as_view(), name="blog-create"),
    path("<int:pk>/", BlogView.as_view(), name="blog-detail"),
    path("<int:pk>/delete/", BlogDeleteView.as_view(), name="blog-delete"),
    path(
        "<int:pk>/soft-delete/",
        SoftBlogDeleteView.as_view(),
        name="blog-soft-delete",
    ),
    path("<int:pk>/publish/", PublishView.as_view(), name="blog-publish"),
]
