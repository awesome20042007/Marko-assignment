from django.urls import path

from . import views

urlpatterns = [

path('', views.index_view, name='home'),

path('education/', views.education_view, name='education'),

]