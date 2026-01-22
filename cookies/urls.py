from django.urls import path
from . import views

app_name = 'cookies_practice'

urlpatterns = [
    path('setcookies/',views.setcookies),
    path('getcookies/',views.getcookies),
    path('delcookies/',views.delcookies)
]
