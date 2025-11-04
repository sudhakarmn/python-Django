from django.urls import path

from . import views
from .views import BookList


from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', views.fake_login, name='login'),
    path('convert/', views.convert_text_to_html, name='convert_text'),
    path('history/', views.view_history, name='view_history'),
    path('download/', views.download_html, name='download_html'),
    path('books/', BookList.as_view(), name='book-list')
]
