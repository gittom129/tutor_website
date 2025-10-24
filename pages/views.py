from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'pages/index.html')
def about(request):
    return render(request, 'pages/about.html')
def contact_us(request):
    return render(request, 'pages/contact_us.html')
def accounts(request):
    return render(request, 'accounts/login' )
