from django.urls import path
from .views import LikePostView, UnlikePostView, CommentListCreateView

urlpatterns = [
    path("like/", LikePostView.as_view(), name="like-post"),
    path("unlike/<int:pk>/", UnlikePostView.as_view(), name="unlike-post"),
    path("comments/<int:post_id>/", CommentListCreateView.as_view(), name="comments"),
]
