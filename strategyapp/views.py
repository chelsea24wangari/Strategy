from django.shortcuts import render


# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services-details.html')

def portfolio(request):
    return render(request, 'portolio.html')

def starter(request):
    return render(request, 'starter-page.html')