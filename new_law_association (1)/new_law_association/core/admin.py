from django.contrib import admin
from .models import Appointment, Lawyer, PracticeArea, Testimonial


@admin.register(Lawyer)
class LawyerAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "experience_years", "order")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(PracticeArea)
class PracticeAreaAdmin(admin.ModelAdmin):
    list_display = ("title", "order")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("client_name", "matter", "is_published")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "lawyer", "practice_area", "preferred_date", "created_at", "is_handled")
    list_filter = ("is_handled", "lawyer", "practice_area")
    list_editable = ("is_handled",)
    search_fields = ("name", "email", "phone")
