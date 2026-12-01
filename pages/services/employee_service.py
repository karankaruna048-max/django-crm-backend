from django.db import transaction

from pages.models import Employee


@transaction.atomic
def create_employee(*, validated_data):

    employee = Employee.objects.create(
        **validated_data
    )

    return employee