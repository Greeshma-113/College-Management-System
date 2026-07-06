from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def faculty(request):
    return HttpResponse("This is Faculty")


def faculty_details(request):
    return HttpResponse("Faculty Details Page")


def faculty_profile(request):
    return HttpResponse("Faculty Profile Page")


# Dynamic URL
def faculty_name(request, name):
    return HttpResponse(f"Faculty Name : {name}")


# JSON Response
def faculty_json(request):
    return JsonResponse({
        "message": "Welcome to Faculty App"
    })


# HTML Response
def faculty_home(request):
    return render(request, "faculty_home.html")