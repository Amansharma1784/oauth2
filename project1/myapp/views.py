from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import userdata
from rest_framework import status
from .serializers import userserializer

class HelloApiView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request):
        return Response({'message':f"hello ,{request.user.username}! this is the protected resource"})
class UserdataApi(APIView):
    permission_classes=[IsAuthenticated]
    
    def get(self,request):
        data=userdata.objects.all()
        serializer=userserializer(data,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer=userserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status = status.HTTP_201_CREATED)
        return  Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)