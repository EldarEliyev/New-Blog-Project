from django.db import models
from django.contrib.auth.models import User 

class Comment(models.Model):
    comment = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    like_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.comment

class Blog(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=False)
    image = models.ImageField(upload_to="blog_image/",  null=True,  blank=True)
    owner = models.ForeignKey(User,  on_delete=models.CASCADE)
    view_count = models.PositiveIntegerField(default=0)
    like_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

