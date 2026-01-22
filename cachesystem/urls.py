
# # 1st way for cacheing using views.py

# from . import views
# from django.urls import path
# 

# app_name = 'cache_system'
 
# urlpatterns = [ 
#     path('', views.course_view, name='course_view'),
#     path('course_1/', views.course_1, name='course_1'),
#     path('course_2/', views.course_2, name='course_2'),
#     path('course_3/', views.Course_3, name='course_3'),
#     path('course_4/', views.Course_4, name='course_4'),
# ]


# # 2nd way for cacheing using urls.py


from . import views
from django.urls import path
from django.views.decorators.cache import cache_page

app_name = 'cache_system'
 
urlpatterns = [ 
    path('', views.course_view, name='course_view'),
    path('course_1/', cache_page(60 * 15)(views.course_1), name='course_1'),
    path('course_2/',views.course_2, name='course_2'),
    path('course_3/', cache_page(60 * 15)(views.Course_3), name='course_3'),
    path('course_4/', cache_page(60 * 15)(views.Course_4), name='course_4'),
]