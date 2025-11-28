from django.urls import path
from . import views
from .views import photo_list, photo_detail
from django.conf import settings
from django.conf.urls.static import static

app_name='restaurantapp'

urlpatterns=[
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('team/', views.TeamView.as_view(), name='team'),
    path('menu/', photo_list, name='photo_list'),
    path('photo/<int:pk>/', views.photo_detail, name='photo_detail'),  
    path("contact/", views.contact, name="contact"),
    path("contact/success/<str:name>/", views.contact_success, name="contact_success"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)