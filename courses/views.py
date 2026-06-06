from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course


@login_required
def course_list(request):

    try:
        user_group = request.user.student.group
        courses = Course.objects.filter(group=user_group)
    except (AttributeError, Exception):
        courses = []

    return render(request, 'courses/list.html', {'courses': courses})


@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'courses/detail.html', {'course': course})