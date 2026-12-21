
# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Course, Lesson, Enrollment, Profile
from .forms import SignUpForm, CourseForm, LessonForm


# Helper function to check user role

def is_instructor(user):
    return (
        hasattr(user, 'profile')
        and user.profile.role == 'Instructor'
    )


def is_student(user):
    return (
        hasattr(user, 'profile')
        and user.profile.role == 'Student'
    )


# 1. User Registration

def signup_view(request):

    if request.method == 'POST':

        form = SignUpForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('course_list')

    else:

        form = SignUpForm()

    return render(
        request,
        'courses/signup.html',
        {'form': form}
    )


# 2. User Login

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('course_list')

    else:

        form = AuthenticationForm()

    return render(
        request,
        'courses/login.html',
        {'form': form}
    )


# 3. User Logout

@login_required
def logout_view(request):

    if request.method == 'POST':

        logout(request)

        return redirect('course_list')

    return redirect('course_list')


# 4. Display All Courses

def course_list(request):

    courses = Course.objects.all()

    return render(
        request,
        'courses/course_list.html',
        {'courses': courses}
    )


# 5. Display Course Details

def course_detail(request, pk):

    course = get_object_or_404(Course, pk=pk)

    enrollment = None

    if request.user.is_authenticated and is_student(request.user):

        enrollment = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).first()

    return render(
        request,
        'courses/course_detail.html',
        {
            'course': course,
            'enrollment': enrollment
        }
    )


# 6. Create Course

@login_required
def create_course(request):

    if not is_instructor(request.user):
        messages.error(request, 'Only instructors can create courses.')
        return redirect('course_list')

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():

            course = form.save(commit=False)

            course.instructor = request.user

            course.save()

            messages.success(request, 'Course created successfully.')

            return redirect('course_detail', pk=course.pk)

    else:

        form = CourseForm()

    return render(
        request,
        'courses/course_form.html',
        {'form': form}
    )


# 7. Edit Course

@login_required
def edit_course(request, pk):

    if not is_instructor(request.user):
        return redirect('course_list')

    course = get_object_or_404(
        Course,
        pk=pk,
        instructor=request.user
    )

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():

            form.save()

            return redirect('course_detail', pk=course.pk)

    else:

        form = CourseForm(instance=course)

    return render(
        request,
        'courses/course_form.html',
        {'form': form}
    )


# 8. Delete Course

@login_required
def delete_course(request, pk):

    if not is_instructor(request.user):
        return redirect('course_list')

    course = get_object_or_404(
        Course,
        pk=pk,
        instructor=request.user
    )

    if request.method == 'POST':

        course.delete()

        messages.success(request, 'Course deleted successfully.')

        return redirect('course_list')

    return render(
        request,
        'courses/course_confirm_delete.html',
        {'course': course}
    )


# 9. Create Lesson

@login_required
def create_lesson(request, pk):

    if not is_instructor(request.user):
        return redirect('course_list')

    course = get_object_or_404(
        Course,
        pk=pk,
        instructor=request.user
    )

    if request.method == 'POST':

        form = LessonForm(request.POST)

        if form.is_valid():

            lesson = form.save(commit=False)

            lesson.course = course

            lesson.save()

            return redirect('course_detail', pk=course.pk)

    else:

        form = LessonForm()

    return render(
        request,
        'courses/lesson_form.html',
        {'form': form, 'course': course}
    )


# 10. Edit Lesson

@login_required
def edit_lesson(request, pk):

    if not is_instructor(request.user):
        return redirect('course_list')

    lesson = get_object_or_404(
        Lesson,
        pk=pk,
        course__instructor=request.user
    )

    if request.method == 'POST':

        form = LessonForm(
            request.POST,
            instance=lesson
        )

        if form.is_valid():

            form.save()

            return redirect(
                'course_detail',
                pk=lesson.course.pk
            )

    else:

        form = LessonForm(instance=lesson)

    return render(
        request,
        'courses/lesson_form.html',
        {
            'form': form,
            'course': lesson.course
        }
    )


# 11. Delete Lesson

@login_required
def delete_lesson(request, pk):

    if not is_instructor(request.user):
        return redirect('course_list')

    lesson = get_object_or_404(
        Lesson,
        pk=pk,
        course__instructor=request.user
    )

    course_id = lesson.course.pk

    if request.method == 'POST':

        lesson.delete()

        return redirect(
            'course_detail',
            pk=course_id
        )

    return render(
        request,
        'courses/course_confirm_delete.html',
        {'lesson': lesson}
    )


# 12. Student Enrollment

@login_required
@require_POST
def enroll_course(request, pk):

    if not is_student(request.user):
        return redirect('course_list')

    course = get_object_or_404(Course, pk=pk)

    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    if created:

        messages.success(request, 'Successfully enrolled!')

    else:

        messages.info(request, 'You are already enrolled.')

    return redirect('dashboard')


# 13. Student Dashboard

@login_required
def dashboard(request):

    if not is_student(request.user):
        return redirect('course_list')

    enrollments = Enrollment.objects.filter(
        student=request.user
    ).select_related('course')

    return render(
        request,
        'courses/dashboard.html',
        {'enrollments': enrollments}
    )


# 14. Display Lesson Details

@login_required
def lesson_detail(request, pk):

    lesson = get_object_or_404(Lesson, pk=pk)

    if is_instructor(request.user):

        if lesson.course.instructor != request.user:
            return redirect('course_list')

    elif is_student(request.user):

        enrolled = Enrollment.objects.filter(
            student=request.user,
            course=lesson.course
        ).exists()

        if not enrolled:
            messages.error(request, 'Enroll in this course first.')
            return redirect('course_detail', pk=lesson.course.pk)

    else:

        return redirect('course_list')

    enrollment = None

    if is_student(request.user):

        enrollment = Enrollment.objects.get(
            student=request.user,
            course=lesson.course
        )

    return render(
        request,
        'courses/lesson_detail.html',
        {
            'lesson': lesson,
            'enrollment': enrollment
        }
    )


# 15. Mark Lesson as Completed

@login_required
@require_POST
def complete_lesson(request, pk):

    if not is_student(request.user):
        return redirect('course_list')

    lesson = get_object_or_404(Lesson, pk=pk)

    enrollment = get_object_or_404(
        Enrollment,
        student=request.user,
        course=lesson.course
    )

    enrollment.completed_lessons.add(lesson)

    messages.success(request, 'Lesson marked as completed.')

    return redirect('lesson_detail', pk=lesson.pk)