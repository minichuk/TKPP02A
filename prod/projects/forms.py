from django import forms
from .models import (
    Clients, Employees, Projects, Tasks, ProjectDocuments,
    ProjectStatuses, TaskStatuses
)


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Projects
        fields = ['name', 'description', 'client', 'status', 'manager',
                  'start_date', 'planned_end_date', 'actual_end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'planned_end_date': forms.DateInput(attrs={'type': 'date'}),
            'actual_end_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ClientForm(forms.ModelForm):
    class Meta:
        model = Clients
        fields = ['name', 'inn', 'contact_person', 'contact_phone']


class TaskForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['project', 'status', 'title', 'description', 'creator',
                  'assigned_to', 'start_date', 'planned_end_date', 'actual_end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'planned_end_date': forms.DateInput(attrs={'type': 'date'}),
            'actual_end_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employees
        fields = ['full_name', 'email', 'position', 'is_active']