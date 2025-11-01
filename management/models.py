from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator

class School(models.Model):
    name = models.CharField(max_length=200, verbose_name="نام مدرسه")
    education_office = models.CharField(max_length=200, verbose_name="نام اداره کل")
    
    def __str__(self):
        return self.name

class AcademicYear(models.Model):
    year_name = models.CharField(max_length=9, verbose_name="سال تحصیلی")  # 1403-1404
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    
    def __str__(self):
        return self.year_name

class Class(models.Model):
    GRADE_CHOICES = [
        ('10', 'دهم'),
        ('11', 'یازدهم'), 
        ('12', 'دوازدهم')
    ]
    
    FIELD_CHOICES = [
        ('network', 'شبکه و نرم‌افزار'),
        ('computer', 'رایانه'),
        ('architecture', 'معماری داخلی'),
        ('accounting', 'حسابداری')
    ]
    
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE, verbose_name="سال تحصیلی")
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, verbose_name="پایه")
    field = models.CharField(max_length=20, choices=FIELD_CHOICES, verbose_name="رشته")
    class_number = models.IntegerField(verbose_name="شماره کلاس")
    
    class Meta:
        unique_together = ['academic_year', 'grade', 'field', 'class_number']
    
    def __str__(self):
        return f"{self.get_grade_display()} - {self.get_field_display()} - کلاس {self.class_number}"

class Student(models.Model):
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, verbose_name="کلاس")
    first_name = models.CharField(max_length=100, verbose_name="نام")
    last_name = models.CharField(max_length=100, verbose_name="نام خانوادگی")
    national_id = models.CharField(
        max_length=13, 
        unique=True,
        verbose_name="شماره شناسنامه"
    )
    student_phone = models.CharField(max_length=11, blank=True, null=True, verbose_name="شماره دانش‌آموز")
    father_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="نام پدر")
    father_phone = models.CharField(max_length=11, blank=True, null=True, verbose_name="شماره پدر")
    mother_phone = models.CharField(max_length=11, blank=True, null=True, verbose_name="شماره مادر")
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def clean(self):
        from django.core.exceptions import ValidationError
        # اعتبارسنجی سفارشی برای شماره شناسنامه
        if self.national_id:
            if len(self.national_id) < 9 or len(self.national_id) > 13:
                raise ValidationError({'national_id': 'شماره شناسنامه باید بین ۹ تا ۱۳ رقم باشد'})
            if not self.national_id.isdigit():
                raise ValidationError({'national_id': 'شماره شناسنامه باید فقط شامل اعداد باشد'})

class DisciplineRecord(models.Model):
    RECORD_TYPES = [
        ('delay', 'تاخیر'),
        ('absence', 'غیبت'),
    ]
    
    SMS_RECIPIENTS = [
        ('father', 'پدر'),
        ('mother', 'مادر'),
        ('none', 'ارسال نشود'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="دانش‌آموز")
    record_date = models.DateField(auto_now_add=True, verbose_name="تاریخ ثبت")
    record_type = models.CharField(max_length=10, choices=RECORD_TYPES, blank=True, null=True, verbose_name="نوع رکورد")
    description = models.TextField(verbose_name="توضیحات")
    sms_sent = models.BooleanField(default=False, verbose_name="پیامک ارسال شد")
    sms_recipient = models.CharField(max_length=10, choices=SMS_RECIPIENTS, default='none', verbose_name="گیرنده پیامک")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.student} - {self.get_record_type_display()} - {self.record_date}"

class ParentVisit(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="دانش‌آموز")
    visit_date = models.DateField(verbose_name="تاریخ مراجعه")
    reason = models.CharField(max_length=200, verbose_name="دلیل مراجعه")
    notes = models.TextField(blank=True, null=True, verbose_name="توضیحات")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.student} - {self.visit_date}"