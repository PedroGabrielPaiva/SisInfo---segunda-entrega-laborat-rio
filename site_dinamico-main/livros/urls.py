from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views

app_name = 'livros'

urlpatterns = [
    path('', views.IndexView.as_view(), name = 'index'),
    path('<int:resenha_id>/', views.detail_resenha, name='detail'), 
    path('update/<int:resenha_id>/', views.update_resenha, name='update'), 
    path('delete/<int:resenha_id>/', views.delete_resenha, name='delete'), 
    path('search/', views.search_resenha, name='search'), 
    path('create/', views.create_resenha, name='create'), 
    path('<int:resenha_id>/createcomments/', views.create_comment, name='create_comment'), 
    path('<int:resenha_id>/comments/', views.view_comments, name='view_comments'), 
    
    path('categoria/', views.CategoryView.as_view(), name='categoria'),
    path("categorias/<int:categoria_id>/", views.category_detail, name="category_detail"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
