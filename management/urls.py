from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *


router = DefaultRouter()
router.register(r'schools', SchoolViewSet)
router.register(r'academic-years', AcademicYearViewSet)
router.register(r'classes', ClassViewSet)
router.register(r'students', StudentViewSet)
router.register(r'discipline-records', DisciplineRecordViewSet)
router.register(r'parent-visits', ParentVisitViewSet)

urlpatterns = [
    path('', include(router.urls)),

    # 🌟 اضافه شده برای هماهنگی کامل با قالب گرافلی (در صورت نیاز به ورود از این مسیر)
    path('grappelli/', include('grappelli.urls')),
    path('report/<int:student_id>/', student_report_view, name='student_report_view'),
    
    
]
