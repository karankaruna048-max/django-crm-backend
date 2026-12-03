from pages.forms import ContactForm
from django.shortcuts import render, redirect, get_object_or_404

from .models import Employee
from .forms import EmployeeForm

from rest_framework.decorators import api_view
from rest_framework.response import Response
from pages.serializers import EmployeeSerializer
from rest_framework.views import APIView
from rest_framework import viewsets ,filters

from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from django_filters.rest_framework import DjangoFilterBackend
from pages.filters import EmployeeFilter

from pages.pagination import EmployeePagination

from pages.task import send_welcome_email

import logging

from rest_framework.pagination import PageNumberPagination



logger = logging.getLogger(__name__)


class TestEmaiAPIView(APIView):

    def post(self, request, **kwargs):

        # logger.info(f"reques:{request.data}")

        email = request.data.get("email")

        if not email:
            logger.exception("Something went wrong")
            return Response({
                "message":"email is required"
            },
            
            status=status.HTTP_400_BAD_REQUEST
            )
        # .delay() Queues the task for a Celery worker.
        task = send_welcome_email.delay(email)

        return Response({
            "message":"email task queued successfully",
            "task_id":task.id
        },
        status=status.HTTP_200_OK
        )


class EmployeeViewSet(viewsets.ModelViewSet):

    queryset = Employee.objects.select_related(
        "department"
    ).all()

    serializer_class = EmployeeSerializer

    permission_classes = [IsAuthenticated]
    
#this things i assign on settings


    # filter_backends = [
    #     DjangoFilterBackend,
    #     filters.SearchFilter,
    #     filters.OrderingFilter,
    #     ]
    filterset_class = EmployeeFilter

    # pagination_class = PageNumberPagination
    pagination_class = EmployeePagination

    # filterset_fields = {
    #     "department":["exact"],
    #     "salary":[
    #         "exact",
    #         "gte",
    #         "lte",
    #         "gt",
    #         "lt"
    #     ]
    # }

    search_fields = [
        "^name",
        "=email",
        "designation",
    ]

    ordering_fields = [
        "name",
        "salary"
    ]

    ordering = ["name"]



# from rest_framework import generics


# class EmployeeListCreateAPIView(
#     generics.ListCreateAPIView
# ):

#     queryset = Employee.objects.all()

#     serializer_class = EmployeeSerializer


# class EmployeeRetrieveUpdateDestroyAPIView(
#     generics.RetrieveUpdateDestroyAPIView
# ):

#     queryset = Employee.objects.all()

#     serializer_class = EmployeeSerializer




class EmployeeListAPIView(APIView):

    def get(self, request):

        employees = Employee.objects.all()

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)


    def post(self, request):

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
class EmployeeDetailAPIView(APIView):

    def get(self, request, pk):

        employee = get_object_or_404(
            Employee,
            pk=pk
        )

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)


    def put(self, request, pk):

        employee = get_object_or_404(
            Employee,
            pk=pk
        )

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def patch(self, request, pk):

        employee = get_object_or_404(
            Employee,
            pk=pk
        )

        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def delete(self, request, pk):

        employee = get_object_or_404(
            Employee,
            pk=pk
        )

        employee.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

@api_view(["GET"])
def employee_list(request):
    employee = Employee.objects.all()

    serializer = EmployeeSerializer(
        employee,
        many = True
    )
    return Response(serializer.data)

@api_view(["POST"])
def employee_create(request):

    serializer = EmployeeSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=201
        )

    return Response(
        serializer.errors,
        status=400
    )


# def employee_create(request):

#     if request.method == "POST":

#         form = EmployeeForm(request.POST , request.FILES)

#         if form.is_valid():

#             form.save()

#             return redirect("employee_create")

#     else:

#         form = EmployeeForm()

#     return render(
#         request,
#         "pages/employee_form.html",
#         {"form": form}
#     )


def employee_update(request, employee_id):

    employee = get_object_or_404(
        Employee,
        id=employee_id
    )

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            instance=employee
        )

        if form.is_valid():

            form.save()

            return redirect("employee_update",
                            employee_id=employee.id)

    else:

        form = EmployeeForm(instance=employee)

    return render(
        request,
        "pages/employee_form.html",
        {"form": form}
    )



def home(request):

    context = {
        "website_name": "Employee Management System",
        "total_employees": 25,
        "message": "Welcome to our employee portal"
    }

    return render(
        request,
        "pages/home.html",
        context
    )


def about(request):

    return render(
        request,
        "pages/about.html"
    )


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data('name')
            email = form.cleaned_data('email')
            message = form.cleaned_data('message')

            print(name)
            print(email)
            print(message)
    else:
        form = ContactForm()

    return render(request,'pages/contact.html',{"form":form})

def employees(request):

    employee_list = [
        {
            "id": 1,
            "name": "Arun",
            "department": "Development",
            "salary": 35000
        },
        {
            "id": 2,
            "name": "Priya",
            "department": "HR",
            "salary": 30000
        },
        {
            "id": 3,
            "name": "Rahul",
            "department": "Testing",
            "salary": 32000
        }
    ]

    context = {
        "employees": employee_list
    }

    return render(
        request,
        "pages/employees.html",
        context
    )