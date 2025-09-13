from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('api/auth/', include("AuthView.urls")),
    path('admin/', admin.site.urls),
]
