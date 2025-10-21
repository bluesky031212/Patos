from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'app1/home.html')

def seeduck(request):
    return render(request, 'app1/see-the-duck.html')