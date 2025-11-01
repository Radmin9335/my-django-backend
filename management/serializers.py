from rest_framework import serializers
from .models import School, AcademicYear, Class, Student, DisciplineRecord, ParentVisit

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = '__all__'

class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = '__all__'

class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source='class_obj.__str__', read_only=True)
    class_obj = ClassSerializer(read_only=True)  # برای نمایش
    class_obj_id = serializers.PrimaryKeyRelatedField(  # ✅ برای نوشتن
        queryset=Class.objects.all(), 
        source='class_obj',
        write_only=True
    )
    
    class Meta:
        model = Student
        fields = '__all__'
        
class DisciplineRecordSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.__str__', read_only=True)
    
    class Meta:
        model = DisciplineRecord
        fields = '__all__'

class ParentVisitSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.__str__', read_only=True)
    
    class Meta:
        model = ParentVisit
        fields = '__all__'