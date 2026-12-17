from django.contrib import admin
from .models import Student
from django.utils.html import format_html



#admin.site.register(Student)
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('show_image', 'name', 'age', 'email')
    readonly_fields = ('show_image',)
    search_fields = ('name', 'email')
    list_filter =('age',)

    @admin.display(description='Profile Photo')
    def show_image(self, obj):
        if obj.profile_photo:
            return format_html('<img src="{}" width="100" height="100">',
        obj.profile_photo.url)
        return "No Image"
    show_image.short_description = 'Profile Photo'


admin.site.site_header = "Texas "
admin.site.site_title = "Student Management"
admin.site.index_title = "Welcome to Admin Dashboard"

# Register your models here.
