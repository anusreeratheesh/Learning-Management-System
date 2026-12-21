from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Profile, Course, Lesson


# Registration Form

class SignUpForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2',
            'role'
        ]

    def save(self, commit=True):

        user = super().save(commit=commit)

        if commit:
            Profile.objects.create(
                user=user,
                role=self.cleaned_data['role']
            )

        return user


# Course Form

class CourseForm(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'title',
            'description'
        ]


# Lesson Form

class LessonForm(forms.ModelForm):

    class Meta:
        model = Lesson

        fields = [
            'title',
            'content',
            'order'
        ]