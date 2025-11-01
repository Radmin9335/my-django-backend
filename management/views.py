from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import render, get_object_or_404
from datetime import date

from .models import School, AcademicYear, Class, Student, DisciplineRecord, ParentVisit
from .resources import StudentResource
from .serializers import *
from tablib import Dataset

# --------------------- API ViewSets ---------------------

class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [permissions.IsAuthenticated]


class AcademicYearViewSet(viewsets.ModelViewSet):
    queryset = AcademicYear.objects.all()
    serializer_class = AcademicYearSerializer
    permission_classes = [permissions.IsAuthenticated]


class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def by_grade_field(self, request):
        grade = request.GET.get('grade')
        field = request.GET.get('field')
        academic_year = request.GET.get('academic_year')
        
        classes = Class.objects.all()
        
        if grade:
            classes = classes.filter(grade=grade)
        if field:
            classes = classes.filter(field=field)
        if academic_year:
            classes = classes.filter(academic_year_id=academic_year)
            
        serializer = self.get_serializer(classes, many=True)
        return Response(serializer.data)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().select_related('class_obj')  # ✅ این خط را اصلاح کنید
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def by_class(self, request):
        class_id = request.GET.get('class_id')
        students = Student.objects.filter(class_obj_id=class_id).select_related('class_obj')  # ✅ اینجا هم اضافه کنید
        serializer = self.get_serializer(students, many=True)
        return Response(serializer.data)
    
    # ✅ اکشن جدید برای ایمپورت اکسل
    @action(detail=False, methods=['post'], url_path='import-excel')
    def import_from_excel(self, request):
        """
        ایمپورت دانش‌آموزان از فایل Excel
        مسیر API: POST /api/students/import-excel/
        """
        excel_file = request.FILES.get('file')
        if not excel_file:
            return Response({"error": "هیچ فایلی ارسال نشده است."},
                            status=status.HTTP_400_BAD_REQUEST)
        
        dataset = Dataset()
        try:
            imported_data = dataset.load(excel_file.read(), format='xlsx')
            resource = StudentResource()
            result = resource.import_data(imported_data, dry_run=False)
            return Response({
                "message": f"{len(imported_data)} ردیف با موفقیت وارد شد.",
                "errors": [str(e.error) for e in result.invalid_rows]
            })
        except Exception as e:
            return Response({"error": str(e)},
                            status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class DisciplineRecordViewSet(viewsets.ModelViewSet):
    queryset = DisciplineRecord.objects.all().select_related('student')  # ✅ اینجا هم بهتر است اضافه شود
    serializer_class = DisciplineRecordSerializer
    permission_classes = [permissions.IsAuthenticated]


class ParentVisitViewSet(viewsets.ModelViewSet):
    queryset = ParentVisit.objects.all().select_related('student')  # ✅ اینجا هم بهتر است اضافه شود
    serializer_class = ParentVisitSerializer
    permission_classes = [permissions.IsAuthenticated]


# --------------------- Student Report View ---------------------

def student_report_view(request, student_id):
    """
    نمایش گزارش کامل دانش‌آموز برای چاپ
    """
    student = get_object_or_404(Student, id=student_id)

    # سوابق انضباطی
    discipline_records = DisciplineRecord.objects.filter(student=student)

    # سوابق دیدار والدین
    parent_visits = ParentVisit.objects.filter(student=student)

    context = {
        "student": student,
        "discipline_records": discipline_records,
        "parent_visits": parent_visits,
        "today": date.today(),
    }
    return render(request, "reports/student_report.html", context)