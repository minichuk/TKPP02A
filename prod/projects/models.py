from django.db import models

# Create your models here.
class Clients(models.Model):
    name = models.CharField(max_length=200)
    inn = models.CharField(max_length=12, blank=True, null=True)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    contact_phone = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'clients'


class Employees(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.CharField(unique=True, max_length=100)
    position = models.CharField(max_length=50)
    is_active = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employees'


class ProjectDocuments(models.Model):
    project = models.ForeignKey('Projects', models.DO_NOTHING, blank=True, null=True)
    name = models.CharField(max_length=200)
    file_path = models.CharField(max_length=500)
    uploaded_by = models.ForeignKey(Employees, models.DO_NOTHING, db_column='uploaded_by', blank=True, null=True)
    uploaded_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_documents'


class ProjectStatuses(models.Model):
    name = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'project_statuses'


class Projects(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    client = models.ForeignKey(Clients, models.DO_NOTHING, blank=True, null=True)
    status = models.ForeignKey(ProjectStatuses, models.DO_NOTHING, blank=True, null=True)
    manager = models.ForeignKey(Employees, models.DO_NOTHING, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    planned_end_date = models.DateField(blank=True, null=True)
    actual_end_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'projects'


class Roles(models.Model):
    name = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'roles'


class TaskAssignments(models.Model):
    task = models.ForeignKey('Tasks', models.DO_NOTHING, blank=True, null=True)
    employee = models.ForeignKey(Employees, models.DO_NOTHING, blank=True, null=True)
    assigned_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'task_assignments'


class TaskStatuses(models.Model):
    name = models.CharField(unique=True, max_length=50)

    class Meta:
        managed = False
        db_table = 'task_statuses'


class Tasks(models.Model):
    project = models.ForeignKey(Projects, models.DO_NOTHING, blank=True, null=True)
    status = models.ForeignKey(TaskStatuses, models.DO_NOTHING, blank=True, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    creator = models.ForeignKey(Employees, models.DO_NOTHING, blank=True, null=True)
    assigned_to = models.ForeignKey(Employees, models.DO_NOTHING, db_column='assigned_to', related_name='tasks_assigned_to_set', blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    planned_end_date = models.DateField(blank=True, null=True)
    actual_end_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tasks'


class UserRoles(models.Model):
    employee = models.ForeignKey(Employees, models.DO_NOTHING, blank=True, null=True)
    role = models.ForeignKey(Roles, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_roles'