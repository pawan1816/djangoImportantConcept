from django.urls import path,include
from . views import page_counter

app_name='page_counter'

urlpatterns = [
    path('',page_counter,name='page_counter'),
]
