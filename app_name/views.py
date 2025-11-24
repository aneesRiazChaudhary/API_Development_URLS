from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def app_name(request):
    # return HttpResponse('<h2>hello world</h2>')
    student_name = [
        {'id': 1, 'name': 'Haider', 'age':25}
    ]
    return HttpResponse(student_name)




    
