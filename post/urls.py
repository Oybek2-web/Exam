from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('post/<int:id>/', views.post_detail, name='detail'),
    path('post/<int:id>/comment/', views.add_comment, name='add_comment'),
]