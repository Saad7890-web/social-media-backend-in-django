from django.contrib.auth.models import AbstractUser
from django.db import models

def avatar_upload_to(instance, filename):
    return f"avatars/user_{instance.id}/{filename}"

class User(AbstractUser):
    bio = models.TextField(blank=True, default="")
    profile_picture = models.ImageField(upload_to=avatar_upload_to, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
