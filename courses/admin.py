from django.contrib import admin
from .models import Course, Teacher, Lesson

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title"]
    search_fields = ["title"]

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["name"]
    search_fields = ["name"]
    filter_horizontal = ["courses"]

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ["title", "course"]
    search_fields = ["title"]
    list_filter = ["course"]
