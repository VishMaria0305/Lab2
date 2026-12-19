from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_datetime.urls')),
    path('weather/', include('app_weather.urls')),
    path('', include('app_store.urls')),
    path('login/', include('app_login.urls')),
    path('wishlist/', include('app_wishlist.urls')),
]
