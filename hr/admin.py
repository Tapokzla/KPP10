from django.contrib import admin
from .models import Department, Position, Project, Employee, ProjectExecution

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = ('emp_id', 'lastname', 'firstname', 'middlename', 'dept', 'pos', 'phone', 'education', 'address')
    search_fields = ('lastname', 'firstname', 'phone')
    list_filter = ('dept', 'pos', 'education')

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('dept_id', 'dept_name', 'phone', 'room_number')

@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('pos_id', 'pos_title', 'base_salary', 'bonus_percent')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('project_id', 'project_name', 'deadline', 'budget')

@admin.register(ProjectExecution)
class ProjectExecutionAdmin(admin.ModelAdmin):
    list_display = ('exec_id', 'project', 'dept', 'start_date')