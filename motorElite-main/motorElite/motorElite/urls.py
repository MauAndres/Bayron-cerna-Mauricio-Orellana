from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
        path('catalog/', include('catalog.urls')),
path('contact/', include('contact.urls')),

    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('vehiculos/', include('vehicles.urls')),
    path('api/', include('api.urls')),
    path('consumer/', include('consumer.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
handler404 = 'core.views.custom_404'
