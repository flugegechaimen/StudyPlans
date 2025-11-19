from django.urls import path

from . import views
from .rests import *

urlpatterns = [
    path("show_plan/<int:plan_id>", views.show_plan, name="show_plan"),
    path("show/<str:obj>", views.show, name="show"),
    path("add", views.add, name="add"),
    path("add_disc_in_plan/<int:plan_id>/<int:disc_id>", views.add_disc_in_plan, name="add_disc_in_plan"),
    path("delete/<str:obj>/<int:id>", views.delete, name="delete"),
    path("api/disciplines/", DisciplineList.as_view(), name="disciplines_list"),
    path("api/disciplines/<int:pk>/", DisciplineDetail.as_view(), name="disciplines_details"),
]