## 1st way for cacheing using views.py


# from django.shortcuts import render
# from django.views.decorators.cache import cache_page


# @cache_page(60)
# def course_view(request):
#     return render(request, 'enroll/course1.html')

# def course_1(request):
#     return render(request, 'enroll/course2.html')

# @cache_page(15)
# def course_2(request):
#     return render(request, 'enroll/course3.html')

# def Course_3(request):
#     return render(request, 'enroll/course4.html')

# @cache_page(10)
# def Course_4(request):
#     return render(request, 'enroll/course5.html')




# 2nd way for cacheing using urls.py

from django.shortcuts import render
from django.views.decorators.cache import cache_page



def course_view(request):
    return render(request, 'enroll/course1.html')

def course_1(request):
    return render(request, 'enroll/course2.html')


def course_2(request):
    return render(request, 'enroll/course3.html')

def Course_3(request):
    return render(request, 'enroll/course4.html')

def Course_4(request):
    return render(request, 'enroll/course5.html')