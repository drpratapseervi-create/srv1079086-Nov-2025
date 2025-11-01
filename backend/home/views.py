from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Shradha HMS — Home</h1><p>Site is up.</p>")
