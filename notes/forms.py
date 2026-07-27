from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User, Course, Note, Attachment


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title"]


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = [
            "title",
            "description",
            "content",
        ]

class AttachmentForm(forms.ModelForm):
    class Meta:
        model = Attachment
        fields = ["file"]

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "email"]