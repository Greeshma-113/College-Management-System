from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def student(request):
    return HttpResponse("This is Student")


def student_details(request):
    return HttpResponse("Student Details Page")


def student_profile(request):
    return HttpResponse("Student Profile Page")


# Dynamic URL
def student_id(request, id):
    return HttpResponse(f"Student ID : {id}")


# JSON Response
def student_json(request):
    return JsonResponse({
        "message": "Welcome to Student App"
    })


# HTML Response
def student_home(request):
    return render(request, "student_home.html")