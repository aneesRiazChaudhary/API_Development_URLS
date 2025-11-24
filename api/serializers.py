# serializers convert data into apropriate data types from json to other types or from other types to json 
from rest_framework import serializers
from app_name.models import student_record
from employees.models import Employee

class Student_recordSerializer(serializers.ModelSerializer):
    class Meta:
        model = student_record
        fields = "__all__"
        
        
        
class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"        