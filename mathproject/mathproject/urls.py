
from django.contrib import admin
from django.urls import path
from mathapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.cylinder_area, name='cylinder_area'),
    path('areaofsurface/', views.cylinder_area, name='areaofsurface'),
]
