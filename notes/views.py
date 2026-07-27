from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, CourseForm, NoteForm, AttachmentForm, ProfileForm
from .models import Course, Note, Attachment
from django.db.models import Q


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {"form": form})


@login_required
def home(request):

    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            course = form.save(commit=False)
            course.owner = request.user
            course.save()

            return redirect("home")

    else:
        form = CourseForm()

    query = request.GET.get("q", "")

    courses = Course.objects.filter(owner=request.user).prefetch_related("notes")

    course_results = []
    note_results = []

    if query:

        course_results = Course.objects.filter(
            owner=request.user
        ).filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

        note_results = Note.objects.filter(
            course__owner=request.user
        ).filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(content__icontains=query)
        )

    return render(
        request,
        "home.html",
        {
            "courses": courses,
            "form": form,
            "query": query,
            "course_results": course_results,
            "note_results": note_results,
        },
    )


@login_required
def delete_course(request, course_id):
    course = Course.objects.get(
        id=course_id,
        owner=request.user
    )

    if request.method == "POST":
        course.delete()
        return redirect("home")

    return redirect("home")


@login_required
def edit_course(request, course_id):
    course = Course.objects.get(
        id=course_id,
        owner=request.user
    )

    if request.method == "POST":
        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():
            form.save()

            return redirect(
                "course_detail",
                course_id=course.id
            )

    else:
        form = CourseForm(instance=course)

    return render(
        request,
        "edit_course.html",
        {
            "form": form,
        },
    )


@login_required
def add_note(request, course_id):
    course = Course.objects.get(
        id=course_id,
        owner=request.user
    )

    if request.method == "POST":
        form = NoteForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            note = form.save(commit=False)
            note.course = course
            note.save()

            return redirect(
                "course_detail",
                course_id=course.id
            )

    else:
        form = NoteForm()

    return render(
        request,
        "add_note.html",
        {
            "form": form,
            "course": course,
        },
    )


@login_required
def note_detail(request, note_id):
    note = Note.objects.get(
        id=note_id,
        course__owner=request.user
    )

    return render(
        request,
        "note_detail.html",
        {
            "note": note,
        },
    )


@login_required
def edit_note(request, note_id):
    note = Note.objects.get(
        id=note_id,
        course__owner=request.user
    )

    if request.method == "POST":
        form = NoteForm(
            request.POST,
            instance=note
        )

        if form.is_valid():
            form.save()

            return redirect(
                "note_detail",
                note_id=note.id
            )

    else:
        form = NoteForm(instance=note)

    return render(
        request,
        "edit_note.html",
        {
            "form": form,
            "note": note,
        },
    )


@login_required
def delete_note(request, note_id):
    note = Note.objects.get(
        id=note_id,
        course__owner=request.user
    )

    if request.method == "POST":

        course_id = note.course.id

        note.delete()

        return redirect(
            "course_detail",
            course_id=course_id
        )

    return render(
        request,
        "delete_note.html",
        {
            "note": note,
        },
    )


@login_required
def course_detail(request, course_id):
    course = Course.objects.get(
        id=course_id,
        owner=request.user
    )

    notes = course.notes.all()

    attachment_count = Attachment.objects.filter(
        note__course=course
    ).count()

    return render(
        request,
        "course_detail.html",
        {
            "course": course,
            "notes": notes,
            "attachment_count": attachment_count,
        },
    )


@login_required
def add_attachment(request, note_id):
    note = Note.objects.get(
        id=note_id,
        course__owner=request.user
    )

    if request.method == "POST":
        form = AttachmentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.note = note
            attachment.save()

            return redirect(
                "note_detail",
                note_id=note.id
            )

    else:
        form = AttachmentForm()

    return render(
        request,
        "add_attachment.html",
        {
            "form": form,
            "note": note,
        },
    )


@login_required
def delete_attachment(request, attachment_id):
    attachment = Attachment.objects.get(
        id=attachment_id,
        note__course__owner=request.user
    )

    if request.method == "POST":
        attachment.file.delete()
        attachment.delete()

    return redirect(
        "note_detail",
        note_id=attachment.note.id
    )


@login_required
def profile(request):

    course_count = Course.objects.filter(
        owner=request.user
    ).count()

    note_count = Note.objects.filter(
        course__owner=request.user
    ).count()

    attachment_count = Attachment.objects.filter(
        note__course__owner=request.user
    ).count()

    return render(
        request,
        "profile.html",
        {
            "course_count": course_count,
            "note_count": note_count,
            "attachment_count": attachment_count,
        },
    )


@login_required
def edit_profile(request):

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            return redirect(
                "profile"
            )

    else:

        form = ProfileForm(
            instance=request.user
        )

    return render(
        request,
        "edit_profile.html",
        {
            "form": form,
        },
    )


@login_required
def live_search(request):

    query = request.GET.get("q", "")

    courses = Course.objects.filter(
        owner=request.user
    ).filter(
        Q(title__icontains=query) |
        Q(description__icontains=query)
    )[:5]


    notes = Note.objects.filter(
        course__owner=request.user
    ).filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(content__icontains=query)
    )[:5]


    results = []


    for course in courses:

        results.append(
            {
                "type": "course",
                "title": course.title,
                "url": f"/course/{course.id}/"
            }
        )



    for note in notes:

        results.append(
            {
                "type": "note",
                "title": note.title,
                "url": f"/note/{note.id}/"
            }
        )



    return JsonResponse(
        {
            "results": results
        }
    )