from email.policy import default

from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=200, verbose_name='Наименование подразделения')

    def __str__(self):
        return self.name


class UserCategory(models.Model):
    name = models.CharField(max_length=250, verbose_name='Категория сотрудника')

    def __str__(self):
        return self.name

class User(models.Model):
    name = models.CharField(max_length=250, verbose_name='ФИО')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name='подразделение', null=True)
    user_category = models.ForeignKey(UserCategory, on_delete=models.CASCADE, verbose_name='Категория', null=True)
    login = models.CharField(max_length=32, verbose_name='Логин', null=True)
    password = models.CharField(max_length=32, verbose_name='Пароль', null=True)
    active = models.BooleanField(default=False, verbose_name='Активный')

    def __str__(self):
        return self.name


class TestType(models.Model):
    name = models.CharField(max_length=250, verbose_name='Тип зачета')

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=250, verbose_name='Категория')

    def __str__(self):
        return self.name


class CourceLink(models.Model):
    name = models.CharField(max_length=200, verbose_name='Наименование курса')
    link = models.CharField(max_length=1500, verbose_name='Ссылка')

    def __str__(self):
        return self.name


class Discipline(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория' )
    name = models.CharField(max_length=250, verbose_name='Наименование')
    links = models.ManyToManyField(CourceLink, verbose_name='Ссылки на курс обучения')
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Преподаватель', related_name= 'user_as_teacher')
    traning_date =  models.DateField(verbose_name='Фактическая дата обучения')
    approve_traning = models.BooleanField(default=False, verbose_name='Обучение пройдено')
    revisor = models.ForeignKey(User,on_delete=models.CASCADE, verbose_name='Принимающий', related_name= 'user_as_revisor')
    test_type = models.ForeignKey(TestType, on_delete=models.CASCADE, verbose_name='Тип зачета')
    plan_test_date = models.DateField(verbose_name='Планируемая дата зачета')
    fact_test_date = models.DateField(verbose_name='Фактическая дата зачета')
    approove_test = models.BooleanField(default=False, verbose_name='Тест пройден')

    def __str__(self):
        return self.name


class Plan(models.Model):
    name = models.CharField(max_length=500, verbose_name='Наименование', default='Типовой план обучения')
    is_base = models.BooleanField(default=False, verbose_name='Типовой')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Обучающийся', null=True, blank=True)
    discipline = models.ManyToManyField(Discipline, verbose_name='Дисциплина')
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name='Подразделение', null=True)

    def __str__(self):
        return self.name

