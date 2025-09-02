from rest_framework import serializers
from.models import Comment,  Blog

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment 
        fields = ["comment",  "like_count"]

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog 
        fields = [ "title",  "description",  "comment",  "owner",  "is_active",  "view_count",  "like_count",  "id"]

