from django.db.models import (
    Sum,
    Avg,
    Max,
    Count,
    Q,
    F
)

from pages.models import Employee, Department


def get_employee_analytics():

    # Overall statistics
    overall = Employee.objects.aggregate(

        total_employees=Count("id"),

        active_employees=Count(
            "id",
            filter=Q(is_active=True)
        ),

        total_salary=Sum("salary"),

        average_salary=Avg("salary"),

        highest_salary=Max("salary")

    )

    # Department-wise employee count
    departments = Department.objects.annotate(

        employee_count=Count("employees")

    ).values(
        "name",
        "employee_count"
    )

    # Employees earning above 30000
    high_salary_employees = Employee.objects.filter(
        salary__gt=30000
    ).values(
        "name",
        "salary"
    )

    return {

        "overall": overall,

        "departments": list(departments),

        "high_salary_employees": list(
            high_salary_employees
        )

    }


from pages.models import Employee
from django.db.models import Avg

def get_total_employees():
    return Employee.objects.count()

def get_active_employees():
   return Employee.objects.filter(is_active=True)

def get_average_salary():
    return Employee.objects.aggregate(
        average_salary = Avg("salary")
    )

def get_high_salary_employee():
    employee = Employee.objects.order_by("-salary").first()
    return employee.name 

def search_employees(query):
    return Employee.objects.filter(
        Q(name__icontains = query)|
        Q(email__icontains = query) |
        Q(designation__icontains = query)
    )

def get_employees_with_department():
    return Employee.objects.select_related("department")
