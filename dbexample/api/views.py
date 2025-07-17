from ninja import Router
from django.shortcuts import get_object_or_404
from api.models import Blog
from api.schemas import BlogIn, BlogOut
from typing import List

router = Router(tags=["DB Example"])


@router.get(
    path="/blogs",
    response=List[BlogOut],
    summary="All blogs",
    description="Retrieve a list of all blog items",
)
def list_blogs(request):
    return Blog.objects.all()


@router.get(path="/blogs/{blog_id}", response=BlogOut)
def get_blog(request, blog_id: int):
    blog = get_object_or_404(Blog, id=blog_id)
    return blog


@router.post("/blogs", response={201: BlogOut})
def create_blog(request, payload: BlogIn):
    blog = Blog.objects.create(**payload.dict())
    return blog


@router.put(path="/blogs/{blog_id}", response=BlogOut)
def update_blog(request, blog_id: int, payload: BlogIn):
    blog = get_object_or_404(Blog, id=blog_id)
    for attr, value in payload.dict().items():
        setattr(blog, attr, value)
    blog.save()
    return blog


@router.delete(path="/blogs/{blog_id}", response={204: None})
def delete_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    blog.delete()
    return 204, None
