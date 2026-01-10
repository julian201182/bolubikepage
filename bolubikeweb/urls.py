from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from inicio import views  # Importamos el archivo completo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), # Usamos el punto para llamar a home
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)