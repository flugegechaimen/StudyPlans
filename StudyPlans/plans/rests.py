from rest_framework import generics
from .models import *
from .serializers import *
from rest_framework.response import Response

class DisciplineList(generics.ListAPIView):
    queryset = Discipline.objects.all()
    serializer_class = DisciplineSerializer

class DisciplineDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Discipline.objects.all()
    serializer_class = DisciplineSerializer

