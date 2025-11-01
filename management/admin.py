from django.contrib import admin
from .models import School, AcademicYear, Class, Student, DisciplineRecord, ParentVisit

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'education_office']
    search_fields = ['name', 'education_office']

@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ['year_name', 'is_active']
    list_filter = ['is_active']

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ['grade', 'field', 'class_number', 'academic_year']
    list_filter = ['grade', 'field', 'academic_year']
    search_fields = ['class_number']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'national_id', 'class_obj']
    list_filter = ['class_obj__grade', 'class_obj__field']
    search_fields = ['first_name', 'last_name', 'national_id']

@admin.register(DisciplineRecord)
class DisciplineRecordAdmin(admin.ModelAdmin):
    list_display = ['student', 'record_type', 'record_date', 'sms_sent']
    list_filter = ['record_type', 'sms_sent', 'record_date']
    search_fields = ['student__first_name', 'student__last_name']

@admin.register(ParentVisit)
class ParentVisitAdmin(admin.ModelAdmin):
    list_display = ['student', 'visit_date', 'reason']
    list_filter = ['visit_date']
    search_fields = ['student__first_name', 'student__last_name', 'reason']

from import_export.admin import ImportExportModelAdmin
from .resources import StudentResource

# جایگزین StudentAdmin موجود با این نسخه جدید:
admin.site.unregister(Student)

@admin.register(Student)
class StudentAdmin(ImportExportModelAdmin):
    resource_class = StudentResource
    list_display = ['first_name', 'last_name', 'national_id', 'class_obj']
    list_filter = ['class_obj__grade', 'class_obj__field']
    search_fields = ['first_name', 'last_name', 'national_id']
    change_list_template = "admin/import_mapping.html"
