from pages.models import Employee


def get_all_employees():

    return Employee.objects.select_related(
        "department"
    ).all()


def get_employee_by_id(*, employee_id):

    return Employee.objects.filter(
        id=employee_id
    ).first()


def get_employees_by_department(*, department_id):

    return Employee.objects.filter(
        department_id=department_id
    )