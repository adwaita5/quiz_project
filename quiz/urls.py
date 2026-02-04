from django.contrib import admin
from django.urls import path
from quiz import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('adwaita-singh/', views.home, name='home'),  # current home page
]

