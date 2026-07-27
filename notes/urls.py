from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/<int:course_id>/', views.course_detail, name='course_detail'),
    path('register/', views.register, name='register'),
    path('delete-course/<int:course_id>/', views.delete_course, name='delete_course'),
    path('edit-course/<int:course_id>/', views.edit_course, name='edit_course'),
    path('add-note/<int:course_id>/', views.add_note, name='add_note'),
    path('note/<int:note_id>/', views.note_detail, name='note_detail'),
    path('edit-note/<int:note_id>/', views.edit_note, name='edit_note'),
    path('delete-note/<int:note_id>/', views.delete_note, name='delete_note'),
    path('add-attachment/<int:note_id>/', views.add_attachment, name='add_attachment'),
    path('delete-attachment/<int:attachment_id>/', views.delete_attachment, name='delete_attachment'),
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('live-search/', views.live_search, name='live_search'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]