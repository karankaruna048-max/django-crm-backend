from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    designation = models.CharField(max_length=100)
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    is_active = models.BooleanField(default=True)
    joining_date = models.DateField(null=True, blank=True)

    department = models.ForeignKey(Department,related_name='employees',on_delete=models.CASCADE,null=True,blank=True)

    profile_image = models.ImageField(
    upload_to="employees/",
    blank=True,
    null=True )
    resume = models.FileField(
    upload_to="resumes/",
    blank=True,
    null=True,
         validators=[
        FileExtensionValidator(
            allowed_extensions=["pdf", "doc", "docx"]
        )
    ]
      )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class EmployeeProfile(models.Model):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    phone = models.CharField(max_length=15)
    address = models.TextField()
    date_of_birth = models.DateField(null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.employee.name}'s Profile"


class Project(models.Model):
    name = models.CharField(max_length=100)
    description=models.TextField()
    employees = models.ManyToManyField(
    Employee,
    blank=True,
    related_name='project'
    )

    def __str__(self):
        return self.name
