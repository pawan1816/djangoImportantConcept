from django.shortcuts import render
from datetime import datetime,timedelta



# def setcookies(request):
#     response= render(request,'students/setcookies.html')
#     response.set_cookie('name','roshan from ranchi',expires=datetime.utcnow()+timedelta(days=2))
#     # response.set_cookie('name','roshan from ranchi',max_age=60)
#     return response

# def getcookies(request):

#     #uesr with save cookies 
#     # name=request.COOKIES['name','Guest']

#     #default as guest withour save cookies
#     name=request.COOKIES.get('name','Guest')
#     return render(request,'students/getcookies.html',{'name':name})


# def delcookies(request):
#     response= render(request,'students/deletecookies.html')
#     response.delete_cookie('name')
#     return response



#   creating signed cookies  it guves extra protection agenst brut force attack
#   HttpResponse.set_signed_cookies 




def setcookies(request):  # request is HttpRequest here
    response = render(request, 'students/setcookies.html')
    response.set_signed_cookie('name', 'roshan from ranchi', salt='nm', expires=datetime.utcnow() + timedelta(days=2))
    return response

def getcookies(request):  # Ensure request is HttpRequest
    try:
        name = request.COOKIES.get_signed_cookie('name', default='guest', salt='nmm')  # Fixed salt to 'nm'
    except:
        name = 'guest'  # Fallback for invalid/missing
    return render(request, 'students/getcookies.html', {'name': name})


def delcookies(request):
    response= render(request,'students/deletecookies.html')
    response.delete_cookie('name')
    return response
