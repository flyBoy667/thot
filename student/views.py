import json
from django.contrib.auth.decorators import permission_required, login_required
import openai
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAI

api_key = ("sk-proj"
           "-P2MB_ReDNeWNi0DpUPe7V12iL_81DJxqbO2npvBCz5gD41BhkEKsgE0hwenns2bacr5oksu1PdT3BlbkFJKLYg0NznIG0VRxhvvwZrqu"
           "WdvFN8e25g4ZwLF36lt11WZzen2LDWjA3CQmQV8lDjZA6SDb8HkA")

client = OpenAI(api_key=api_key)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
]


# Create your views here.

@login_required
@permission_required(['student.can_view_student_home'], raise_exception=True)
def home_page(request):
    return render(request, 'student/student_home.html')


def courses(request):
    return render(request, 'student/cours.html')


def courses_detail(request):
    return render(request, 'student/courses-details.html')


@csrf_exempt
def open_ai_response(request):
    if request.method == "POST":
        body = json.loads(request.body)
        data = body.get('message')
        messages.append(
            {"role": "user", "content": data},
        )
        try:
            chat = client.chat.completions.create(model="gpt-3.5-turbo", messages=messages)
            reply = chat.choices[0].message.content
            return JsonResponse({"result": reply})
        except openai.APIError as e:
            print(e)
            return JsonResponse({"error": e})

    return JsonResponse({"error": "Requête non autorisée."}, status=400)
