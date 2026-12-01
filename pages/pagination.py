
from rest_framework.pagination import PageNumberPagination


class EmployeePagination(PageNumberPagination):

    page_size = 10

    page_size_query_param = "page_size"

    max_page_size = 100


# from rest_framework.pagination import LimitOffsetPagination


# class EmployeePagination(LimitOffsetPagination):

#     default_limit = 10

#     max_limit = 100




# from rest_framework.pagination import CursorPagination


# class EmployeePagination(CursorPagination):

#     page_size = 10

#     ordering = "-id"