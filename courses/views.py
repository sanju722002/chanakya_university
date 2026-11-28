from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from .models import StudentInquiry, Course
import json


# Home page
def home(request):
    return render(request, 'index.html')


# Register API
@csrf_exempt
def register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            StudentInquiry.objects.create(
                name=data.get('name'),
                course=data.get('course'),
                email=data.get('email'),
                phone=data.get('phone'),
                consent=data.get('consent')
            )

            return JsonResponse({'message': 'Registered successfully'})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request'})

def courses_list(request):
    courses = Course.objects.all().values()
    return JsonResponse(list(courses), safe=False)



def faculty_by_course(request, id):
    # Temporary static data (you can connect DB later)
    data = {
        "course_id": id,
        "faculty": ["Dr. Sharma", "Prof. Rao"]
    }
    return JsonResponse(data)