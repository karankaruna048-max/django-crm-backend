from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import EmployeeViewSet , TestEmaiAPIView

from .auth_api_views import (
    RegisterAPIView,
    LogoutAPIView
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)


router = DefaultRouter()

router.register(
    "employees",
    EmployeeViewSet,
    basename="employee"
)


urlpatterns = [

    path("register/", RegisterAPIView.as_view()),

    path("token/", TokenObtainPairView.as_view()),

    path("token/refresh/", TokenRefreshView.as_view()),

    path("token/verify/", TokenVerifyView.as_view()),

    path("logout/", LogoutAPIView.as_view()),

    path("test-email/",TestEmaiAPIView.as_view()),

    path("", include(router.urls)),

]






# urlpatterns= [
#     path("",views.home,name="home"),
#     path("about/",views.about,name="about"),
#     path("contact/",views.contact,name="contact"),
#     path("employees/",views.employee_list,name="employee_list_api"),
#     path(
#     "employees/<int:pk>/",
#     views.EmployeeDetailAPIView.as_view(),
#     name="employee_detail_api"
# ),


# path(
#     "employees/",
#     views.EmployeeListCreateAPIView.as_view()
# ),

# path(
#     "employees/<int:pk>/",
#     views.EmployeeRetrieveUpdateDestroyAPIView.as_view()
# ),






#     path(
#         "employees/create/",
#         views.employee_create,
#         name="employee_create_api"
#     ),

#     path(
#         "employees/<int:employee_id>/edit/",
#         views.employee_update,
#         name="employee_update"
#     ),
#      path(
#         "register/",
#         register_view,
#         name="register"
#     ),

#     path(
#         "login/",
#         CustomLoginView.as_view(),
#         name="login"
#     ),

#     path(
#         "logout/",
#         logout_view,
#         name="logout"
#     ),

#     path(
#     "dashboard/",
#     dashboard_view,
#     name="dashboard"
#     ),


#     path(
#         "manager-dashboard/",
#         auth_view.manager_dashboard,
#         name="manager_dashboard"
#     ),

#     path(
#         "employee-dashboard/",
#         auth_view.employee_dashboard,
#         name="employee_dashboard"
#     ),
# ]