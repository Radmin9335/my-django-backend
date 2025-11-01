import re
import pandas as pd
from import_export import resources
from django.db import transaction
from .models import Student, Class, AcademicYear


class StudentResource(resources.ModelResource):
    """
    Resource برای ایمپورت دانش‌آموزها از فایل Excel
    پشتیبانی از نام ستون متفاوت
    """

    def get_field_name(self, header):
        """
        تشخیص خودکار نام ستون‌ها (حتی اگر متفاوت نوشته شده باشند)
        """
        header = re.sub(r'\s+', '', str(header))  # حذف فاصله‌ها و نرمال‌سازی
        mapping = {
            'نام': 'first_name',
            'نامدانشآموز': 'first_name',
            'نامخانوادگی': 'last_name',
            'فامیلی': 'last_name',
            'کدمیلی': 'national_id',
            'کدملی': 'national_id',
            'نامپدر': 'father_name',
            'پایه': 'grade',
            'رشته': 'field',
            'رشتهتحصیلی': 'field',
            'شمارهکلاس': 'class_number',
            'سالتحصیلی': 'academic_year',
        }
        for key, value in mapping.items():
            if key in header:
                return value
        return None

    def get_or_init_instance(self, instance_loader, row):
        """
        بازنویسی متد برای نرمال‌سازی نام ستون‌ها
        """
        normalized_row = {}
        for header, value in row.items():
            field_name = self.get_field_name(header)
            if field_name:
                normalized_row[field_name] = value
        return super().get_or_init_instance(instance_loader, normalized_row)

    @transaction.atomic
    def before_import_row(self, row, **kwargs):
        """
        قبل از ذخیره هر ردیف:
        - کلاس مرتبط را می‌سازد اگر وجود نداشت
        - بررسی تکرار بر اساس کد ملی
        """
        grade = str(row.get('grade')).strip()
        field = str(row.get('field')).strip()
        academic_year_name = str(row.get('academic_year')).strip()
        class_number = int(row.get('class_number'))

        academic_year, _ = AcademicYear.objects.get_or_create(year_name=academic_year_name)
        class_obj, _ = Class.objects.get_or_create(
            academic_year=academic_year,
            grade=grade,
            field=field,
            class_number=class_number
        )

        row['class_obj'] = class_obj.id

        # جلوگیری از ثبت تکراری
        national_id = str(row.get('national_id')).strip()
        if Student.objects.filter(national_id=national_id).exists():
            raise Exception(f"دانش‌آموز با کد ملی {national_id} قبلاً ثبت شده است.")

    class Meta:
        model = Student
        import_id_fields = ['national_id']
        skip_unchanged = True
        report_skipped = True
