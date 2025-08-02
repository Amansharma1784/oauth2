from django.urls import path
from .views import index,login,callback

urlpatterns = [
    path('',index, name='index'),
    path('login/', login, name='login'),
    path('callback/',callback, name='callback'),
]
