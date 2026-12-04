from django.urls import path
from . import views

urlpatterns = [
    path('', views.dish_list, name='dish_list'),
    path('dish/<int:pk>/', views.dish_detail, name='dish_detail'),
    path('dish/new/', views.dish_create, name='dish_create'),
    path('dish/<int:pk>/edit/', views.dish_update, name='dish_update'),
    path('dish/<int:pk>/delete/', views.dish_delete, name='dish_delete'),
    path('dish/<int:pk>/like/', views.dish_like, name='dish_like'),
    path('signup/', views.signup, name='signup'),
]