from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Blog(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=256)
    created_at = models.DateTimeField(auto_now_add=True)
    content = models.TextField()
    is_deleted = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    views = models.IntegerField(default=0)
