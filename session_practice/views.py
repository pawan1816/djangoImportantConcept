from django.shortcuts import render

def setsessions(request):
    request.session['name'] = 'my name is pawan i am leaving in ranchi, i am currently fellin alone, and hopeless. but soon everything will be okay'
    request.session['lastname']='paik'
    # request.session.set_expiry(0)
    request.session.set_expiry(10)
    return render(request,'students/setsessions.html')



def getsession(request):
    # name=request.session['name'] 
    name=request.session.get('name',default='guest')
    lastname=request.session.get('lastname',default='nothing')
    keys=request.session.keys()
    items=request.session.items()
    age=request.session.setdefault('age','26')

    #method are follow use as per requirement
    print(request.session.get_session_cookie_age())
    print(request.session.get_expiry_age())
    print(request.session.get_expiry_date())
    print(request.session.get_expire_at_browser_close())

    return render(request,'students/getsessions.html',{'name':name,'lastname':lastname,'keys':keys,'items':items,'age':age})


def delsession(request):
    # if 'name' in request.session:
    #     del request.session['name']
    request.session.flush()
    request.session.clear_expired()
    return render(request,'students/delsessions.html')



# some more methods are there to test the cookies is supportable in the users browser or not ???


# session setting