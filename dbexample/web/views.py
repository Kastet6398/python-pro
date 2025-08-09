from django.urls import reverse_lazy
from django.views import View
from django.views.generic import DeleteView, ListView
from django.views.generic.edit import UpdateView, CreateView
from django.views.generic.detail import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from web.models import Blog
from web.mixins import (
    SoftDeleteMixin,
    StaffRequiredMixin,
    OwnershipOrAdminRequiredMixin,
    ViewCountMixin,
    PublishMixin,
    NotDeletedMixin,
    PublishedRequiredMixin,
    NotDeletedListMixin,
    AuthorMixin,
    PublishedRequiredListMixin,
)


class BlogCreateView(LoginRequiredMixin, AuthorMixin, CreateView):
    model = Blog
    fields = ["title", "content"]
    success_url = reverse_lazy("home")
    template_name = "web/create.html"


class SoftBlogDeleteView(
    LoginRequiredMixin, OwnershipOrAdminRequiredMixin, SoftDeleteMixin, DeleteView
):
    model = Blog
    success_url = reverse_lazy("home")
    template_name = "web/confirm_delete.html"


class BlogDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = Blog
    success_url = reverse_lazy("home")
    template_name = "web/confirm_delete.html"


class BlogListView(NotDeletedListMixin, PublishedRequiredListMixin, ListView):
    model = Blog
    template_name = "web/blogs.html"
    context_object_name = "blogs"


class BlogView(ViewCountMixin, NotDeletedMixin, PublishedRequiredMixin, DetailView):
    model = Blog
    template_name = "web/blog.html"
    context_object_name = "blog"


class PublishView(
    LoginRequiredMixin, OwnershipOrAdminRequiredMixin, PublishMixin, UpdateView
):
    model = Blog
    fields = []
    template_name = "web/publish.html"
    success_url = reverse_lazy("home")
