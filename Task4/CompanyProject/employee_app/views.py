from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db.models import F
from .models import Department, Employee, LeaveApplication
from .serializers import DepartmentSerializer, EmployeeSerializer, LeaveApplicationSerializer


# Create your views here.
# 1. Create Department
@api_view(['POST'])
def create_department(request):
    serializer = DepartmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 2. Create Employee
@api_view(['POST'])
def create_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 3. Set Base Salary
@api_view(['POST'])
def set_base_salary(request):
    emp_id = request.data.get('id')
    salary = request.data.get('baseSalary')
    try:
        employee = Employee.objects.get(id=emp_id)
        employee.baseSalary = salary
        employee.save()
        return Response({'message': 'Salary updated successfully'})
    except Employee.DoesNotExist:
        return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)

# 4. Update Leave Count
@api_view(['PUT'])
def update_leave(request):
    emp_id = request.data.get('employeeId')
    month = request.data.get('month')
    year = request.data.get('year')
    leaves = request.data.get('leaves')

    leave_obj, created = LeaveApplication.objects.get_or_create(
        employee_id=emp_id,
        month=month,
        year=year,
        defaults={'leaves': leaves}
    )

    if not created:
        leave_obj.leaves += int(leaves)
        leave_obj.save()

    return Response({'message': 'Leaves updated successfully'})

# 5. Calculate Payable Salary
@api_view(['POST'])
def calculate_salary(request):
    emp_id = request.data.get('employeeId')
    month = request.data.get('month')
    year = request.data.get('year')

    try:
        employee = Employee.objects.get(id=emp_id)
        leave_obj = LeaveApplication.objects.filter(employee=employee, month=month, year=year).first()
        leaves = leave_obj.leaves if leave_obj else 0
        payable_salary = employee.baseSalary - (leaves * (employee.baseSalary / 25))
        return Response({'payable_salary': payable_salary})
    except Employee.DoesNotExist:
        return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)

# 6. High Earners in Department (Top 3 unique salaries)
@api_view(['GET'])
def high_earners_in_department(request, dept_id):
    salaries = Employee.objects.filter(department_id=dept_id).order_by('-baseSalary').values_list('baseSalary', flat=True).distinct()[:3]
    employees = Employee.objects.filter(department_id=dept_id, baseSalary__in=salaries)
    serializer = EmployeeSerializer(employees, many=True)
    return Response(serializer.data)

# 7. High Earners in a Specific Month
@api_view(['GET'])
def high_earners_in_month(request, month, year):
    leaves = LeaveApplication.objects.filter(month=month, year=year)
    emp_salaries = []
    for leave in leaves:
        payable = leave.employee.baseSalary - (leave.leaves * (leave.employee.baseSalary / 25))
        emp_salaries.append({'employee': leave.employee, 'payable_salary': payable})
    emp_salaries.sort(key=lambda x: x['payable_salary'], reverse=True)
    top_earners = [x['employee'] for x in emp_salaries[:3]]
    serializer = EmployeeSerializer(top_earners, many=True)
    return Response(serializer.data)
