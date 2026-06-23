from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from .models import (
    Projects, Clients, Tasks, Employees,
    ProjectStatuses, TaskStatuses
)
from .forms import ProjectForm, ClientForm, TaskForm, EmployeeForm


# ==================== ПРОЕКТЫ ====================

class ProjectListView(LoginRequiredMixin, ListView):
    model = Projects
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        search = self.request.GET.get('search')

        if status:
            queryset = queryset.filter(status_id=status)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search) |
                Q(client__name__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statuses'] = ProjectStatuses.objects.all()
        context['current_status'] = self.request.GET.get('status', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Projects
    template_name = 'projects/project_detail.html'
    context_object_name = 'project'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = self.object.tasks_set.all()
        context['documents'] = self.object.projectdocuments_set.all()
        return context


class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Projects
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        messages.success(self.request, 'Проект успешно создан!')
        return super().form_valid(form)


class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Projects
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        messages.success(self.request, 'Проект успешно обновлен!')
        return super().form_valid(form)


class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Projects
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Проект успешно удален!')
        return super().delete(request, *args, **kwargs)


# ==================== КЛИЕНТЫ ====================

class ClientListView(LoginRequiredMixin, ListView):
    model = Clients
    template_name = 'projects/client_list.html'
    context_object_name = 'clients'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(inn__icontains=search) |
                Q(contact_person__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Clients
    form_class = ClientForm
    template_name = 'projects/client_form.html'
    success_url = reverse_lazy('client_list')

    def form_valid(self, form):
        messages.success(self.request, 'Клиент успешно добавлен!')
        return super().form_valid(form)


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Clients
    form_class = ClientForm
    template_name = 'projects/client_form.html'
    success_url = reverse_lazy('client_list')

    def form_valid(self, form):
        messages.success(self.request, 'Клиент успешно обновлен!')
        return super().form_valid(form)


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Clients
    template_name = 'projects/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')


# ==================== ЗАДАЧИ ====================

class TaskListView(LoginRequiredMixin, ListView):
    model = Tasks
    template_name = 'projects/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        project_id = self.request.GET.get('project')
        status_id = self.request.GET.get('status')

        if project_id:
            queryset = queryset.filter(project_id=project_id)
        if status_id:
            queryset = queryset.filter(status_id=status_id)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statuses'] = TaskStatuses.objects.all()
        context['current_status'] = self.request.GET.get('status', '')
        context['current_project'] = self.request.GET.get('project', '')
        return context


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Tasks
    form_class = TaskForm
    template_name = 'projects/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Задача успешно создана!')
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Tasks
    form_class = TaskForm
    template_name = 'projects/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Задача успешно обновлена!')
        return super().form_valid(form)


class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Tasks
    template_name = 'projects/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')


# ==================== СОТРУДНИКИ ====================

class EmployeeListView(LoginRequiredMixin, ListView):
    model = Employees
    template_name = 'projects/employee_list.html'
    context_object_name = 'employees'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(full_name__icontains=search) |
                Q(email__icontains=search) |
                Q(position__icontains=search)
            )
        return queryset


class EmployeeCreateView(LoginRequiredMixin, CreateView):
    model = Employees
    form_class = EmployeeForm
    template_name = 'projects/employee_form.html'
    success_url = reverse_lazy('employee_list')

    def form_valid(self, form):
        messages.success(self.request, 'Сотрудник успешно добавлен!')
        return super().form_valid(form)


class EmployeeUpdateView(LoginRequiredMixin, UpdateView):
    model = Employees
    form_class = EmployeeForm
    template_name = 'projects/employee_form.html'
    success_url = reverse_lazy('employee_list')

    def form_valid(self, form):
        messages.success(self.request, 'Сотрудник успешно обновлен!')
        return super().form_valid(form)


class EmployeeDeleteView(LoginRequiredMixin, DeleteView):
    model = Employees
    template_name = 'projects/employee_confirm_delete.html'
    success_url = reverse_lazy('employee_list')