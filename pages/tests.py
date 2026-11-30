# from django.test import SimpleTestCase
# from pages.utils import calculate_discount
# # Create your tests here.

# class DiscountTestCase(SimpleTestCase):

#     def test_discount_calculate(self):

#         result = calculate_discount(1000,10)

#         self.assertEqual(result,900)

#     def test_invalid_discount(self):

#         with self.assertRaises(ValueError):
#             calculate_discount(1000, 150)

from django.test import TestCase

from .models import Employee


class EmployeeModelTestCase(TestCase):

    def setUp(self):

        self.employee = Employee.objects.create(
            name="Arun",
            email="arun@example.com",
            salary=30000
        )

    def test_employee_creation(self):

        self.assertEqual(
            self.employee.name,
            "Arun"
        )

    def test_employee_email(self):

        self.assertEqual(
            self.employee.email,
            "arun@example.com"
        )

    def test_employee_exists(self):

        self.assertTrue(
            Employee.objects.filter(
                email="arun@example.com"
            ).exists()
        )



        
from django.urls import reverse

# class EmployeeViewTestCase(TestCase):

#     def test_employee_list_page(self,**kwargs):

#         response = self.client.get(
#             reverse(
#                 "employee-list",
#                 kwargs={"version": "v1"}
#             )
#         )

#         self.assertEqual(response.status_code,200)


#without jwt
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase

from rest_framework import status


User = get_user_model()


class EmployeePermissionTestCase(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="arun",
            email="arun@example.com",
            password="StrongPassword123!"
        )

    def test_authenticated_access(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.get(
            "/api/v1/employees/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )


#with jwt

def test_protected_endpoint(self):

    login_response = self.client.post(
        reverse("token_obtain_pair"),
        {
            "username": "arun",
            "password": "StrongPassword123!"
        },
        format="json"
    )

    access_token = login_response.data["access"]

    self.client.credentials(
        HTTP_AUTHORIZATION=f"Bearer {access_token}"
    )

    response = self.client.get(
        "/api/v1/employees/"
    )

    self.assertEqual(
        response.status_code,
        status.HTTP_200_OK
    )
