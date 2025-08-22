from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    # 🔎 Custom Search
    @action(detail=False, methods=['get'])
    def search(self, request):
        name = request.GET.get('name', None)
        course = request.GET.get('course', None)
        age = request.GET.get('age', None)

        students = Student.objects.all()

        if name:
            students = students.filter(name__icontains=name)
        if course:
            students = students.filter(course__icontains=course)
        if age:
            students = students.filter(age=age)

        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    # ✏️ Custom Update (works like PUT/PATCH)
    @action(detail=True, methods=['put', 'patch'])
    def update_student(self, request, pk=None):
        try:
            student = self.get_object()
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
