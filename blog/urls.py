from django.urls import path, include
from rest_framework.routers import DefaultRouter
from.views import CommentViewSet,  BlogViewSet,  comment_list, create_comment, update_comment, delete_comment,  blog_list,  create_blog, update_blog, delete_blog

router = DefaultRouter()

router.register(r"comments",  CommentViewSet)
router.register(r"blogs",  BlogViewSet)

urlpatterns = [
    path("comment_list/",  comment_list,  name="comment_list"),
    path("create_comment/",  create_comment, name="create_comment"),
    path("update_comment/<int:pk>/",  update_comment, name="update_comment"),
    path("delete_comment/<int:pk>/",  delete_comment,  name="delete_comment"),

    path("blog_list/",  blog_list,  name="blog_list"),
    path("create_blog/",  create_blog, name="create_blog"),
    path("update_blog/<int:pk>/",  update_blog,  name="update_blog"),
    path("delete_blog/<int:pk>/",  delete_blog,  name="delete_blog"),

    path("blog_api/", include(router.urls))
]