from ninja import ModelSchema, Schema
from api.models import Blog
from datetime import datetime


class BlogIn(ModelSchema):
    class Meta:
        model = Blog
        fields = ["title", "content"]


class BlogOut(ModelSchema):
    id: int

    class Meta:
        model = Blog
        fields = "__all__"


class ErrorResponse(Schema):
    detail: str
