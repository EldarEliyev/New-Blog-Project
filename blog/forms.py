from django import forms
from.models import Comment, Blog

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["comment",  "like_count"]

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog 
        fields = ["title",  "description",  "comment",  "is_active",  "image",  "owner",  "view_count",  "like_count"]


        