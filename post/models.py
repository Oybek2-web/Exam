from django.db import models
# from django.contrib.auth.models import User
#
#
# class Davron(models.Model):
#     photo = models.ImageField(upload_to='images/', blank=True, null=True)
#     video = models.FileField(upload_to='video/', blank=True, null=True)
#     title = models.CharField(max_length=50)
#     description = models.TextField(max_length=300)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     phone = models.CharField(max_length=13, blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return self.title
#
#
# class Profil(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='store_profil')
#     profil_photo = models.ImageField(upload_to='images/', blank=True, null=True)
#     name = models.CharField(max_length=30)
#     surname = models.CharField(max_length=30)
#     about_you = models.TextField(blank=True)
#     phone_number = models.CharField(max_length=13, blank=True)
#
#     def __str__(self):
#         return self.name










from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __init__(self, *args, **kwargs):
        super().__init__(args, kwargs)
        self.comments = None

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text
