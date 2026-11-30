import django_filters

from pages.models import Employee


class EmployeeFilter(django_filters.FilterSet):

    joining_date_after = django_filters.DateFilter(
        field_name="joining_date",
        lookup_expr="gte"
    )

    joining_date_before = django_filters.DateFilter(
        field_name="joining_date",
        lookup_expr="lte"
    )

    class Meta:
        model = Employee

        fields = {
            "department": ["exact"],
            "is_active": ["exact"],
            "salary": [
                "exact",
                "gte",
                "lte",
                "gt",
                "lt"
            ]
        }