```
Learning Management System (LMS)

Role-Based Learning Platform

Project Description

A Django-based web application that enables instructors to create and manage courses and lessons, while students can browse courses, enroll, access learning materials, and track their learning progress.

Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Django Template Language (DTL)

Key Features

- Role-Based Authentication: Separate Instructor and Student roles with appropriate access permissions.
- Course Management: Instructors can create, view, update, and delete courses and lessons.
- Student Enrollment: Students can enroll in courses with duplicate enrollment prevention.
- Student Dashboard: Displays enrolled courses and lesson completion progress.
- Django Admin: Provides administrative management of courses, lessons, instructors, and enrollments.

Database Models

- Instructor
- Course
- Lesson
- Enrollment

Project Structure

Learning-Management-System/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── lms_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── courses/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
```
