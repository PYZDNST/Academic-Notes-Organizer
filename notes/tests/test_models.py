from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile

from ..models import User, Course, Note, Attachment


class UserModelTest(TestCase):

    def test_create_user(self):

        user = User.objects.create_user(
            username="testuser",
            password="testpassword"
        )

        self.assertEqual(
            user.username,
            "testuser"
        )



class CourseModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="parsa",
            password="12345"
        )


    def test_create_course(self):

        course = Course.objects.create(
            owner=self.user,
            title="Python",
            description="Python Programming"
        )


        self.assertEqual(
            course.title,
            "Python"
        )


        self.assertEqual(
            course.owner,
            self.user
        )



class NoteModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="parsa",
            password="12345"
        )


        self.course = Course.objects.create(
            owner=self.user,
            title="Python"
        )


    def test_create_note(self):

        note = Note.objects.create(
            course=self.course,
            title="Variables",
            content="Python variables explanation"
        )


        self.assertEqual(
            note.title,
            "Variables"
        )


        self.assertEqual(
            note.course,
            self.course
        )



class AttachmentModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="parsa",
            password="12345"
        )


        self.course = Course.objects.create(
            owner=self.user,
            title="Python"
        )


        self.note = Note.objects.create(
            course=self.course,
            title="Test Note",
            content="Content"
        )


    def test_create_attachment(self):

        file = SimpleUploadedFile(
            "test.txt",
            b"test file content"
        )


        attachment = Attachment.objects.create(
            note=self.note,
            file=file
        )


        self.assertEqual(
            attachment.note,
            self.note
        )


        self.assertTrue(
            attachment.file.name.startswith("notes/")
        )


        self.assertTrue(
            attachment.file.name.endswith(".txt")
        )