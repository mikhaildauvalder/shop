from django.contrib.auth.models import User
from django.db import models


def profile_avatar_directory_path(instance: 'Profile', filename: str) -> str:
    return 'profiles/profile_{name}/avatar/{filename}'.format(
        name=instance.user.username,
        filename=filename
    )

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=300)
    agreement_accepted = models.BooleanField(default=False)
    avatar = models.ImageField(null=True, blank=True, upload_to=profile_avatar_directory_path)