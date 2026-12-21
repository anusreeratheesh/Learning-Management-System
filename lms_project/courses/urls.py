from django.urls import path

from . import views


urlpatterns = [

    # Authentication

    path('signup/', views.signup_view, name='signup'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),


    # Courses

    path('', views.course_list, name='course_list'),

    path('course/<int:pk>/', views.course_detail, name='course_detail'),

    path('course/create/', views.create_course, name='create_course'),

    path('course/<int:pk>/edit/', views.edit_course, name='edit_course'),

    path('course/<int:pk>/delete/', views.delete_course, name='delete_course'),


    # Lessons

    path(
        'course/<int:pk>/lesson/create/',
        views.create_lesson,
        name='create_lesson'
    ),

    path(
        'lesson/<int:pk>/edit/',
        views.edit_lesson,
        name='edit_lesson'
    ),

    path(
        'lesson/<int:pk>/delete/',
        views.delete_lesson,
        name='delete_lesson'
    ),

    path(
        'lesson/<int:pk>/',
        views.lesson_detail,
        name='lesson_detail'
    ),

    path(
        'lesson/<int:pk>/complete/',
        views.complete_lesson,
        name='complete_lesson'
    ),


    # Enrollment and Dashboard

    path(
        'course/<int:pk>/enroll/',
        views.enroll_course,
        name='enroll_course'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

]