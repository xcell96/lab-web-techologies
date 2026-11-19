from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
  path('', views.home, name='home'),
  path('login/', views.login, name='login'),
  path('home/', views.home, name='home'),
  path('chatbot/', views.chatbot, name='chatbot'),
  path('galerie/', views.galerie, name='galerie'),
  path('loading/', views.loading, name='loading'),
  path('register/', views.register, name='register'),
  path('universities/', views.universities, name='universities')
]

if settings.DEBUG:
  urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)