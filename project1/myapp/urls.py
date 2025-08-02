from django.urls import path
from .views import HelloApiView ,UserdataApi  #,callback_view

urlpatterns = [
    path('hello/', HelloApiView.as_view(), name='hello_api'),
     path('userdata/', UserdataApi.as_view(), name='hello_api'),
    
]