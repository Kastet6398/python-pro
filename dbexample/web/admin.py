from django.contrib import admin
from django import forms
from django.utils import timezone
from web.models import Blog


class BlogAdminForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = "__all__"
        widgets = {"content": forms.Textarea(attrs={"rows": 7, "cols": 40})}

    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) > 100:
            raise forms.ValidationError("Title cannot be longer than 100 characters")
        return title

    def clean_content(self):
        content = self.cleaned_data["content"]
        if len(content) < 20:
            raise forms.ValidationError("Content must be at least 20 characters long")

        if len(content) > 2000:
            raise forms.ValidationError("Content cannot be longer than 2000 characters")

        return content


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    form = BlogAdminForm
    list_display = ("id", "title", "content", "is_published", "is_deleted", "author")
    list_filter = ("created_at", "author", "is_published", "is_deleted")
    search_fields = ("title", "created_at")
    ordering = ("title", "created_at", "author")
    list_editable = ("title", "is_published", "is_deleted")
    readonly_fields = ("created_at", "author")
    list_per_page = 5

    fieldsets = (
        ("General", {"fields": ("title", "content", "author")}),
        ("Availability", {"fields": ("is_published", "is_deleted")}),
        ("Timestamp", {"fields": ("created_at",)}),
    )
