from django.shortcuts import render

# Create your views here.

def index_view(request):

    context = {

        'student_name': 'Awesome Collins',

        'tagline': 'Aspiring Django Developer'

    }

    return render(request, 'pages/index.html', context)


def education_view(request):

    context = {

        'school_name': 'Refactory Academy',

        'graduation_year': 2026

    }

    return render(request, 'pages/education.html', context)