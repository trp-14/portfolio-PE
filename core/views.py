import json
import re
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_POST
from .models import Project, Experience, Skill, ContactMessage


@ensure_csrf_cookie
def index(request):
    return render(request, 'core/index.html', {
        'projects': Project.objects.all(),
        'experiences': Experience.objects.all(),
        'skills': Skill.objects.all(),
    })


@require_POST
def contact(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'error': 'Invalid request.'}, status=400)

    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()

    errors = {}
    if not name:
        errors['name'] = 'Name is required.'
    if not email:
        errors['email'] = 'Email is required.'
    elif not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        errors['email'] = 'Enter a valid email address.'
    if not message:
        errors['message'] = 'Message is required.'

    if errors:
        return JsonResponse({'errors': errors}, status=422)

    ContactMessage.objects.create(name=name, email=email, message=message)
    return JsonResponse({'ok': True})
