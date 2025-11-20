from django.forms import ModelForm
from .models import *
from django import forms
from datetime import date

YEAR_CHOICES = [str(year) for year in range(date.today().year, date.today().year+2)]
# Подразделения
class DepartmentAddForm(ModelForm):
    class Meta:
        model = Department
        fields = ['name']
        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control', 'placeholder':'Введите название отдела'})
        }

# Категории пользователей
class UserCategoryAddForm(ModelForm):
    class Meta:
        model = UserCategory
        fields = ['name']
        widgets = {
            'name':forms.TextInput(attrs={'class':'form-control', 'placeholder':'категория пользователя'})
        }

# Пользователи
class UserAddForm(ModelForm):
    class Meta:
        model = User
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for k,v in self.fields.items():
            v.widget.attrs= {'class':'form-control', 'placeholder':f'Введите {v.label}'}
            if k == 'active':
                v.widget.attrs={'class':'form-check-input'}



# Типы проверки зачетов
class TestTypeAddForm(ModelForm):
    class Meta:
        model = TestType
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Тип проверки зачетов'})
        }

# Категории дисциплин
class CategoryAddForm(ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Категория дисциплины'})
        }

# Ссылка на курс обучения
class CourceLinkAddForm(ModelForm):
    class Meta:
        model = CourceLink
        fields = ['name', 'link']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Отображаемое название ссылки'}),
            'link': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'гиперссылка на материаллы курса'})
        }

# Дисциплина для изучения
class DisciplineAddForm(ModelForm):
    class Meta:
        model = Discipline
        fields = ['category', 'name', 'links', 'teacher',
                  'traning_date', 'approve_traning', 'revisor',
                  'test_type', 'plan_test_date', 'fact_test_date', 'approove_test']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control', 'placeholder': 'Категория'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название'}),
            'links': forms.SelectMultiple(attrs={'class': 'form-control', 'placeholder': 'Курсы обучения'}),
            'taecher': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Обучающий'}),
            'traning_date': forms.SelectDateWidget(years=YEAR_CHOICES),
            'approve_traning': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'revisor': forms.Select(attrs={'class': 'form-control', 'placeholder': 'Проверяющий'}),
            'test_type': forms.Select(attrs={'class': 'form-control', 'placeholder': 'Формат проверки'}),
            'plan_test_date': forms.SelectDateWidget(years=YEAR_CHOICES),
            'fact_test_date': forms.SelectDateWidget(years=YEAR_CHOICES),
            'approove_test': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }





# План обучения
class PlanAddForm(ModelForm):
    class Meta:
        model = Plan
        fields = ['name', 'is_base', 'user', 'department']
        widgets = {
            'name':forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название плана'}),
            'is_base':forms.CheckboxInput(attrs={'class':'form-check-input'}),
            'user':forms.Select(attrs={'class':'form-control'}),
            'department':forms.Select(attrs={'class':'form-controll'})
        }