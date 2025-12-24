from django.db import models

class Department(models.Model):
    dept_id = models.AutoField(primary_key=True)
    dept_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, null=True)
    room_number = models.IntegerField(null=True)

    class Meta:
        db_table = 'departments' 
        managed = False 

    def __str__(self):
        return self.dept_name  

class Position(models.Model):
    pos_id = models.AutoField(primary_key=True)
    pos_title = models.CharField(max_length=100)
    base_salary = models.DecimalField(max_digits=10, decimal_places=2)
    bonus_percent = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'positions'
        managed = False

    def __str__(self):
        return self.pos_title

class Project(models.Model):
    project_id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=100)
    deadline = models.DateField(null=True)
    budget = models.DecimalField(max_digits=12, decimal_places=2, null=True)

    class Meta:
        db_table = 'projects'
        managed = False

    def __str__(self):
        return self.project_name

class Employee(models.Model):
    emp_id = models.AutoField(primary_key=True)
    lastname = models.CharField(max_length=50)
    firstname = models.CharField(max_length=50)
    middlename = models.CharField(max_length=50, null=True)
    address = models.CharField(max_length=200, null=True)
    phone = models.CharField(max_length=20, null=True)
    education = models.CharField(max_length=20, null=True)
    dept = models.ForeignKey(Department, on_delete=models.DO_NOTHING, db_column='dept_id')
    pos = models.ForeignKey(Position, on_delete=models.DO_NOTHING, db_column='pos_id')

    class Meta:
        db_table = 'employees'
        managed = False

    def __str__(self):
        return f"{self.lastname} {self.firstname}"

class ProjectExecution(models.Model):
    exec_id = models.AutoField(primary_key=True)
    project = models.ForeignKey(Project, on_delete=models.DO_NOTHING, db_column='project_id')
    dept = models.ForeignKey(Department, on_delete=models.DO_NOTHING, db_column='dept_id')
    start_date = models.DateField(null=True)

    class Meta:
        db_table = 'project_execution'
        managed = False