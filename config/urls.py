from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Nawab's Table"
admin.site.site_title = "Nawab's Table Admin"
admin.site.index_title = "আপনার রেস্টুরেন্ট ম্যানেজ করুন"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('menu/', include('menu.urls')),
    path('reviews/', include('reviews.urls')),
    path('', include('core.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)