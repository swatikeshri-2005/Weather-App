from django.contrib import admin # type: ignore
from django.urls import path # type: ignore
from main import views  # import your app views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # homepage
]
