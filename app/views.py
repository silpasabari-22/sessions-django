from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.
def set_session(request):
    request.session['username']='silpa'
    return HttpResponse("session data set")


def get_session(request):
    username=request.session.get('username')
    return HttpResponse(f"hello{username}")

def del_session(request):
    request.session.flush()
    return HttpResponse("session data deleted")


def set_cookie(request):
    responce=HttpResponse("Cookie set")
    responce.set_cookie('user_name','john')
    return responce

def get_cookie(request):
    user_name=request.COOKIES.get('user_name','Guest')
    return HttpResponse(f"Hello,{user_name}")

def delete_cookie(request):
    responce=HttpResponse("cookie deleted")
    responce.delete_cookie('user_name')
    return responce