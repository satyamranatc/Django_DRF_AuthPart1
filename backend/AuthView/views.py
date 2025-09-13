from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password, check_password

from .serializers import UserSerializer
from .models import UserModel



@api_view(["POST"])
def register(request):

    if "password" in request.data:
        request.data["password"] = make_password(request.data["password"])

    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)
    

@api_view(["POST"])

def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    user = UserModel.objects.filter(email=email).first()

    if(user):
        if(check_password(password,user.password)):
            return Response({'message': 'Login successful',"userData":UserSerializer(user).data})
        else:
            return Response({'message': 'Invalid credentials'})
    else:
        return Response({'message': 'Invalid credentials'})

