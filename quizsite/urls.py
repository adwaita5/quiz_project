from django.contrib import admin
from django.urls import path
from quiz import views
from django.views.generic import RedirectView  # only if using redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('adwaita-singh/', views.home, name='home'),
    # optional redirect to make root go to your name
    path('', RedirectView.as_view(url='/adwaita-singh/')),
]
