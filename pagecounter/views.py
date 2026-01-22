from django.shortcuts import render

def page_counter(request):
    page_visits = request.session.get('page_visits', 0)
    page_visits += 1
    request.session['page_visits'] = page_visits
    return render(request, 'mycounter/page_counter.html', {'page_visits': page_visits})