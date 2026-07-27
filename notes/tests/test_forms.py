from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile

from ..forms import (
    RegisterForm,
    CourseForm,
    NoteForm,
    AttachmentForm,
    ProfileForm
)

from ..models import User



class RegisterFormTest(TestCase):

    def test_register_form_valid(self):

        form = RegisterForm(
            data={
                "username": "newstudent",
                "email": "student@example.com",
                "password1": "VeryStrongPassword12345!",
                "password2": "VeryStrongPassword12345!",
            }
        )

        self.assertTrue(
            form.is_valid()
        )



    def test_register_form_password_mismatch(self):

        form = RegisterForm(
            data={
                "username": "newstudent",
                "email": "student@example.com",
                "password1": "VeryStrongPassword12345!",
                "password2": "WrongPassword12345!",
            }
        )

        self.assertFalse(
            form.is_valid()
        )



class CourseFormTest(TestCase):

    def test_course_form_valid(self):

        form = CourseForm(
            data={
                "title": "Python"
            }
        )

        self.assertTrue(
            form.is_valid()
        )



    def test_course_form_without_title(self):

        form = CourseForm(
            data={}
        )

        self.assertFalse(
            form.is_valid()
        )



class NoteFormTest(TestCase):

    def test_note_form_valid(self):

        form = NoteForm(
            data={
                "title": "Variables",
                "description": "Python variables",
                "content": "Explanation"
            }
        )

        self.assertTrue(
            form.is_valid()
        )



    def test_note_form_without_content(self):

        form = NoteForm(
            data={
                "title": "Variables",
                "description": "Python variables",
                "content": ""
            }
        )

        self.assertFalse(
            form.is_valid()
        )



class AttachmentFormTest(TestCase):

    def test_attachment_form_valid(self):

        file = SimpleUploadedFile(
            "test.txt",
            b"file content"
        )


        form = AttachmentForm(
            files={
                "file": file
            }
        )


        self.assertTrue(
            form.is_valid()
        )



class ProfileFormTest(TestCase):

    def test_profile_form_valid(self):

        user = User.objects.create_user(
            username="oldname",
            email="old@test.com",
            password="12345"
        )


        form = ProfileForm(
            data={
                "username": "newname",
                "email": "new@test.com"
            },
            instance=user
        )


        self.assertTrue(
            form.is_valid()
        )