from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets
from.models import Comment, Blog
from.forms import CommentForm, BlogForm
from.serializers import CommentSerializer, BlogSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer 

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

#Comment CRUD:

def comment_list(request):
    comments = Comment.objects.all()
    return render(request,  "comment_list.html",  {"comments": comments})

def create_comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm()
    return render(request,  "create_comment.html",  {"form": form})

def update_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm(instance=comment)
    return render(request,  "update_comment.html",  {"form": form})

def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        comment.delete()
        return redirect("comment_list")
    return render(request,  "delete_comment.html",  {"comment": comment})

#Blog CRUD:

def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request,  "blog_list.html",  {"blogs": blogs})

def create_blog(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("blog_list")
    else:
        form = BlogForm()
    return render(request,  "create_blog.html",  {"form": form})

def update_blog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        form = BlogForm(request.POST,  request.FILES,  instance=blog)
        if form.is_valid():
            form.save()
            return redirect("blog_list")
    else:
        form = BlogForm(instance=blog)
    return render(request,  "update_blog.html",  {"form": form})

def delete_blog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        blog.delete()
        return redirect("blog_list")
    return render(request,  "delete_blog.html",  {"blog": blog})