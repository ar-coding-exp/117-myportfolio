from django.contrib import admin
from django.urls import path, include
from portfolio import views   
    
urlpatterns = [ 
    #path('/',views.home_view,name="home"),
    path("", views.about_me_view, name="about_me"),
    path('experience/',views.experience_view, name="experience"),
    path('contact/',views.contact_view, name="contact"),
   ]