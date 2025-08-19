from django.urls import path
from . import views
urlpatterns = [
    path('add_client', views.add_client, name='add-client'),
    path('jp/', views.just_page, name='just_page'),
]