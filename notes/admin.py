from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Course, Note


admin.site.register(Course)
admin.site.register(Note)
admin.site.register(User, UserAdmin)