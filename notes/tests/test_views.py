from django.test import TestCase
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile

from ..models import User, Course, Note, Attachment



class ViewTestSetup(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="parsa",
            password="12345",
            email="parsa@test.com"
        )


        self.client.login(
            username="parsa",
            password="12345"
        )


        self.course = Course.objects.create(
            owner=self.user,
            title="Python",
            description="Python Course"
        )


        self.note = Note.objects.create(
            course=self.course,
            title="Variables",
            description="Python variables",
            content="Explanation"
        )



class HomeViewTest(ViewTestSetup):


    def test_home_view_authenticated(self):

        response = self.client.get(
            reverse("home")
        )


        self.assertEqual(
            response.status_code,
            200
        )


        self.assertContains(
            response,
            "Python"
        )



    def test_create_course_from_home(self):

        response = self.client.post(
            reverse("home"),
            {
                "title": "Django"
            }
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertTrue(
            Course.objects.filter(
                title="Django"
            ).exists()
        )



class CourseViewTest(ViewTestSetup):


    def test_course_detail_view(self):

        response = self.client.get(
            reverse(
                "course_detail",
                args=[self.course.id]
            )
        )


        self.assertEqual(
            response.status_code,
            200
        )


        self.assertContains(
            response,
            "Python"
        )



    def test_delete_course(self):

        response = self.client.post(
            reverse(
                "delete_course",
                args=[self.course.id]
            )
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertFalse(
            Course.objects.filter(
                id=self.course.id
            ).exists()
        )



class NoteViewTest(ViewTestSetup):


    def test_note_detail_view(self):

        response = self.client.get(
            reverse(
                "note_detail",
                args=[self.note.id]
            )
        )


        self.assertEqual(
            response.status_code,
            200
        )


        self.assertContains(
            response,
            "Variables"
        )



    def test_add_note(self):

        response = self.client.post(
            reverse(
                "add_note",
                args=[self.course.id]
            ),
            {
                "title": "Functions",
                "description": "Functions note",
                "content": "Python functions"
            }
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertTrue(
            Note.objects.filter(
                title="Functions"
            ).exists()
        )



    def test_delete_note(self):

        response = self.client.post(
            reverse(
                "delete_note",
                args=[self.note.id]
            )
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertFalse(
            Note.objects.filter(
                id=self.note.id
            ).exists()
        )



class AttachmentViewTest(ViewTestSetup):


    def test_add_attachment(self):

        file = SimpleUploadedFile(
            "test.txt",
            b"file content"
        )


        response = self.client.post(
            reverse(
                "add_attachment",
                args=[self.note.id]
            ),
            {
                "file": file
            }
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertTrue(
            Attachment.objects.filter(
                note=self.note
            ).exists()
        )



    def test_delete_attachment(self):

        file = SimpleUploadedFile(
            "test.txt",
            b"file content"
        )


        attachment = Attachment.objects.create(
            note=self.note,
            file=file
        )


        response = self.client.post(
            reverse(
                "delete_attachment",
                args=[attachment.id]
            )
        )


        self.assertEqual(
            response.status_code,
            302
        )


        self.assertFalse(
            Attachment.objects.filter(
                id=attachment.id
            ).exists()
        )



class ProfileViewTest(ViewTestSetup):


    def test_profile_view(self):

        response = self.client.get(
            reverse("profile")
        )


        self.assertEqual(
            response.status_code,
            200
        )


        self.assertContains(
            response,
            "1"
        )



class LiveSearchViewTest(ViewTestSetup):


    def test_live_search_course(self):

        response = self.client.get(
            reverse("live_search"),
            {
                "q": "Python"
            }
        )


        self.assertEqual(
            response.status_code,
            200
        )


        data = response.json()


        self.assertEqual(
            data["results"][0]["type"],
            "course"
        )



    def test_live_search_note(self):

        response = self.client.get(
            reverse("live_search"),
            {
                "q": "Variables"
            }
        )


        self.assertEqual(
            response.status_code,
            200
        )


        data = response.json()


        self.assertEqual(
            data["results"][0]["type"],
            "note"
        )