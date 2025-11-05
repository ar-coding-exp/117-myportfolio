from django.shortcuts import render


def home_view(request):
    return render(request, 'portfolio/base.html')

def about_me_view(request):
    return render(request, 'portfolio/about_me.html')

def experience_view(request):
    return render(request, 'portfolio/experience.html')
    
# Create your views here.
