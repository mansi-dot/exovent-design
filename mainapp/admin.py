from django.contrib import admin
from .models import Enquiry, Project, ProjectImage

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "phone", "email", "created_at", "is_contacted")
    list_filter = ("is_contacted", "created_at")
    search_fields = ("name", "company", "email", "phone", "event_name", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_contacted",)

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "is_featured", "is_published", "display_order")
    list_filter = ("is_published", "is_featured")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProjectImageInline]
