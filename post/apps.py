from django.apps import AppConfig



class PostConfig(AppConfig):
    name = 'accounts'

    def ready(self):
        import post.signals   # ← shu bo'lmasa signal ishlamaydi