from django.shortcuts import render
from django.core.cache import cache


# get or set cache manually

# def course_view(request):
#     mv=cache.get_or_set('course_1','raj',30,version=2)  # here 60*15 means 15 minutes
#     context={
#         'mv':mv
#     }
#     return render(request, 'enroll/course1.html',context)



# set_many and get_many cache manually

# def course_view(request):
#     data = {'course_1':'raj',
#             'course_2':'ram',
#             'course_3':'rohit'}
#     cache.set_many(data,30,version=2)  # here 60*15 means 15 minutes    
#     mv=cache.get_many(['course_1','course_2','course_3'],version=2)
#     print(mv)
#     context={
#         'mv':mv
#     }
#     return render(request, 'enroll/course1.html',context)



# delete cache manually
# def course_view(request):
#     deleted=cache.delete('course_1',version=1)
#     print(deleted)
#     mv=cache.get('course_1',version=1)
#     context={
#         'mv':mv
#     }
#     return render(request, 'enroll/course1.html',context)


# decrement and increment cache manually

# def course_view(request):
#     cache.set('course_1',10,300,version=1)  
#     cache.decr('course_1',delta=1,version=1)
#     # cache.incr('course_1',delta=2,version=1)
#     mv=cache.get('course_1',version=1)
#     print(mv)
#     context={
#         'mv':mv
#     }
#     return render(request, 'enroll/course1.html',context)



#clearall cache manually    
def course_view(request):
    cache.clear()

    mv=cache.get('course_1','has_expired')
    if mv == 'has_expired':         
        print("Data is not in cache")
        mv={"name":"Then One","duration":"30 days","price":"9999"}
        cache.set('course_1',mv,300)  # here 60*15 means 15 minutes
    else:
        print("Data is in cache")
    context={
        'mv':mv
    }
    return render(request, 'enroll/course1.html',context)




# set and get cache manually
# --------------------------
# def course_view(request):
#     mv=cache.get('course_1','has_expired')
#     if mv == 'has_expired':
#         print("Data is not in cache")
#         mv="Then One"
#         cache.set('course_1',mv,30)  # here 60*15 means 15 minutes
#     else:
#         print("Data is in cache")
#     context={
#         'mv':mv
#     }
#     return render(request, 'enroll/course1.html',context)

