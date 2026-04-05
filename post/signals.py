from django.db.models.signals import post_save
from django.dispatch import receiver
from post.models import Post
from notifications.models import Notification

@receiver(post_save, sender=Post)
def create_post_notification(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            title="Yangi post qo'shildi",
            content=f"{instance.title} nomli post yaratildi",
            to_user=instance.author
        )