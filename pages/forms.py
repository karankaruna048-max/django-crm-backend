
from django import forms
from .models import Employee


class ContactForm(forms.Form):

    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(
        widget=forms.Textarea,
        min_length=10
    )


class EmployeeForm(forms.ModelForm):

    class Meta:

        model = Employee

        fields = [
            "name",
            "email",
            "designation",
            "salary",
            "is_active",
            "joining_date",
            "department",
            "profile_image",
            "resume",
        ]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Employee name"
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Employee email"
                }
            ),

            "joining_date": forms.DateInput(
                attrs={"type": "date"}
            ),

            "salary": forms.NumberInput(
                attrs={"step": "0.01"}
            ),
        }

    def clean_profile_image(self):
        image = self.cleaned_data.get("profile_image")

        if image:

            if image.size > 2* 1024 * 1024:

                raise forms.validationError(
                    "Image size must be below 2 MB."
                )
        return image

    def clean_resume(self):

        resume = self.cleaned_data.get("resume")
        if resume:
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    "Resume size must be below 5 MB."
                )    
        return resume
    
    def clean_salary(self):

        salary = self.cleaned_data["salary"]

        if salary <= 0:
            raise forms.ValidationError(
                "Salary must be greater than zero."
            )

        return salary

    def clean_name(self):

        name = self.cleaned_data["name"].strip()

        if not name:
            raise forms.ValidationError(
                "Employee name cannot be empty."
            )

        return name
