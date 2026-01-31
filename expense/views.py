from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
import json
@csrf_exempt
def signup(request):
    if request.method=='POST':
        data=json.loads(request.body)
        fullname=data.get("FullName")
        email=data.get("Email")
        password=data.get("Password")
    if userDetail.objects.filter(Email=email).exists():
        return JsonResponse({'message':'Email already exists'},status=400)
    userDetail.objects.create(FullName=fullname,Email=email,Password=password)
    return JsonResponse({'message':'User registered successfully'},status=201)
    