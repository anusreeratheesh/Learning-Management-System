
# Register your models here.
from django.contrib import admin

from .models import Profile, Course, Lesson, Enrollment


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = ('user', 'role')

    list_filter = ('role',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = ('title', 'instructor', 'created_at')

    search_fields = ('title', 'description')

    list_filter = ('created_at',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):

    list_display = ('title', 'course', 'order')

    list_filter = ('course',)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):

    list_display = ('student', 'course', 'enrolled_at')

    list_filter = ('enrolled_at',)