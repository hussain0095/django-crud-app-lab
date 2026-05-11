from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('cats/', views.cats_index, name='index'),
    path('cats/create/', views.cat_create, name='cat-create'),
    path('cats/<int:cat_id>/add_feeding/', views.add_feeding, name='add-feeding'),
    path('feedings/<int:feeding_id>/delete/', views.feeding_delete, name='feeding-delete'),
    path('cats/<int:cat_id>/update/', views.cat_update, name='cat-update'),
    path('cats/<int:cat_id>/delete/', views.cat_delete, name='cat-delete'),
    path('cats/<int:cat_id>/', views.cats_detail, name='detail'),
]