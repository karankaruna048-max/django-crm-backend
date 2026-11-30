from django.contrib import admin

from .models import Employee, Department, EmployeeProfile, Project

@admin.register(Employee)

class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'designation',
        'salary',
        'is_active',
        'joining_date',
    )

    search_fields = (
        'name',
        'email',
        'designation',
    )

    list_filter = (
        'is_active',
        'designation',
    )

    ordering = ('-id',)

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display =('id' , 'name')
    search_fields =('name',)

@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'employee', 'phone')
    search_fields = ('employee__name', 'phone')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = ('id', 'name')

    search_fields = ('name',)
    