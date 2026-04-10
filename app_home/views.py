from django.shortcuts import render

def HomePage(request):
    return render(request,  'app_home/index.html')
