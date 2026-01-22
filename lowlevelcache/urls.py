from . import views
from django.urls import path

app_name = 'low_level_cache'
 
urlpatterns = [ 
    path('', views.course_view, name='course_view'),
]