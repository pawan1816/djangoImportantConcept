from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('cookies/', include('cookies.urls', namespace='cookies_practice')),
    # path('sessions/', include('session_practice.urls', namespace='sessions_practice')),
    # path('pagecounter/', include('pagecounter.urls', namespace='page_counter')),
    path('cachesystem/', include('cachesystem.urls', namespace='cache_system')),
    path('lowlevelcache/', include('lowlevelcache.urls', namespace='low_level_cache')),
]
