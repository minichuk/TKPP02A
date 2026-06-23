from django.contrib import admin
from .models import (
    Clients, Employees, ProjectDocuments, ProjectStatuses, Projects,
    Roles, TaskAssignments, TaskStatuses, Tasks, UserRoles
)


@admin.register(Employees)
class EmployeesAdmin(admin.ModelAdmin):
    list_display = ['id', 'full_name', 'email', 'position', 'is_active']
    list_filter = ['is_active', 'position']
    search_fields = ['full_name', 'email']
    ordering = ['full_name']


@admin.register(Clients)
class ClientsAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'inn', 'contact_person', 'contact_phone']
    search_fields = ['name', 'inn', 'contact_person']
    ordering = ['name']


@admin.register(ProjectStatuses)
class ProjectStatusesAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']


@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'client', 'status', 'manager', 'start_date', 'planned_end_date']
    list_filter = ['status', 'manager', 'client']
    search_fields = ['name', 'description', 'client__name']
    ordering = ['-created_at']
    raw_id_fields = ['client', 'manager']


@admin.register(TaskStatuses)
class TaskStatusesAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']


@admin.register(Tasks)
class TasksAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'project', 'status', 'assigned_to', 'start_date', 'planned_end_date']
    list_filter = ['status', 'project', 'assigned_to']
    search_fields = ['title', 'description']
    ordering = ['-created_at']


@admin.register(TaskAssignments)
class TaskAssignmentsAdmin(admin.ModelAdmin):
    list_display = ['id', 'task', 'employee', 'assigned_at']
    list_filter = ['employee']
    search_fields = ['task__title', 'employee__full_name']
    ordering = ['-assigned_at']


@admin.register(Roles)
class RolesAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']


@admin.register(UserRoles)
class UserRolesAdmin(admin.ModelAdmin):
    list_display = ['id', 'employee', 'role']
    list_filter = ['role']
    search_fields = ['employee__full_name', 'role__name']


@admin.register(ProjectDocuments)
class ProjectDocumentsAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'project', 'uploaded_by', 'uploaded_at']
    list_filter = ['project', 'uploaded_by']
    search_fields = ['name', 'project__name']
    ordering = ['-uploaded_at']