from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from .models  import *
from .forms import *


def show_plan(request, plan_id):
    forms_set = {}
    if plan_id != 0:
        plan= Plan.objects.get(pk=plan_id)
        disc = plan.discipline.all()
        for discipline in disc:
            disc_form = DisciplineAddForm(instance=discipline)
            forms_set[discipline.id] = disc_form

    forms_set[0] = DisciplineAddForm()

    return render(request,'plan.html',{ 'forms':forms_set,'obj':'discipline','plan_id':plan_id})

def add_disc_in_plan(request, plan_id, disc_id):
    if disc_id == 0:
        form = DisciplineAddForm(request.POST)
    else:
        form = DisciplineAddForm(request.POST, instance=Discipline.objects.get(pk=disc_id))
    instance = form.save()
    print(plan_id)
    if plan_id == 0:
        user = User.objects.get(pk=1)
        name = 'Типовой план'
        department = Department.objects.get(pk=1)
        plan = Plan(name=name, department=department, user=user, is_base=True)
        plan.save()
    else:
        print(instance)
        plan = Plan.objects.get(pk=plan_id)
    if disc_id == 0:
        plan.discipline.add(instance)
    plan.save()

    return HttpResponseRedirect(f'/plans/show_plan/{plan_id}')


# Универсальная форма добавления итемов
def add(request):
    form = ModelForm
    obj = request.POST['obj']
# Отделы
    if obj == 'department':
        form = DepartmentAddForm(request.POST)
# Категория пользователя
    if obj == 'user_cat':
        form = UserCategoryAddForm(request.POST)
# Пользователи
    if obj == 'user':
        form = UserAddForm(request.POST)
# Типы проверки зачетов
    if obj == 'test_type':
        form = TestTypeAddForm(request.POST)
# Категории дисциплин
    if obj == 'category':
        form = CategoryAddForm(request.POST)
# Ссылки на курсы обучения
    if obj == 'course_link':
        form = CourceLinkAddForm(request.POST)
# Дисциплины
    if obj == 'discipline':
        form = DisciplineAddForm(request.POST)
# Планы обучения
    if obj == 'plan':
        form = PlanAddForm(request.POST)
    form.save()
    redir = 'show/'+obj
    return HttpResponseRedirect(redir)


# Универсальная форма отображения списков
def show(request, obj):
    items = []
    form = ModelForm
# Отделы
    if obj == 'department':
        form = DepartmentAddForm
        items = Department.objects.all()
# Категории пользователей
    if obj == 'user_cat':
        form = UserCategoryAddForm
        items = UserCategory.objects.all()
# Пользователи
    if obj == 'user':
        form = UserAddForm(request.POST)
        items = User.objects.all()
# Типы проверки зачетов
    if obj == 'test_type':
        form = TestTypeAddForm(request.POST)
        items = TestType.objects.all()
# Категории дисциплин
    if obj == 'category':
        form = CategoryAddForm(request.POST)
        items = Category.objects.all()
# Ссылки на курсы обучения
    if obj == 'course_link':
        form = CourceLinkAddForm(request.POST)
        items = CourceLink.objects.all()
# Дисциплины
    if obj == 'discipline':
        form = DisciplineAddForm(request.POST)
        items = Discipline.objects.all()
# Планы обучения
    if obj == 'plan':
        form = PlanAddForm(request.POST)
        items = Plan.objects.all()
    return render(request, 'items.html', {'form': form,'items':items, 'obj':obj})


# Универсальная форма для удаления итемов
def delete(request, obj, id):
    item = ''
    if obj == 'departments':
        item = Department.objects.get(pk=id)
# Категории пользователей
    if obj == 'user_cat':
        item = UserCategory.objects.get(pk=id)
# Пользователи
    if obj == 'user':
        item = User.objects.get(pk=id)
# Типы проверки зачетов
    if obj == 'test_type':
        item = TestType.objects.get(pk=id)
# Категории дисциплин
    if obj == 'category':
        item = Category.objects.get(pk=id)
# Ссылки на курсы обучения
    if obj == 'course_link':
        item = CourceLink.objects.get(pk=id)
# Дисциплины
    if obj == 'discipline':
        item = Discipline.objects.get(pk=id)
# планы обучения
    if obj == 'plan':
        item = Plan.objects.get(pk=id)

    if item != '':
        item.delete()
    redir = '/plans/show/' + obj
    return HttpResponseRedirect(redir)