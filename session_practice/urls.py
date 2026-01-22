from django.urls import path
from . import views

app_name = 'sessions_practice'

urlpatterns = [
    path('set/',views.setsessions),
    path('get/',views.getsession),
    path('del/',views.delsession),
]
