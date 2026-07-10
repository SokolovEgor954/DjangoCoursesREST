from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly
from django.db.models  import Count
from .models import Course, Student, Enrollment
from .serializers import CourseSerializer, StudentSerializer, EnrollmentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [SearchFilter]
    search_fields = ['username', 'email']

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().prefetch_related('enrollments__student')
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def get_queryset(self):
        queryset = Course.objects.all().prefetch_related('enrollments__student')
        queryset = queryset.annotate(student_count=Count('enrollments'))

        student_filter = self.request.query_params.get('student_count')

        if student_filter:
            queryset = queryset.filter(student_count__gte=student_filter)

        return queryset

class EnrollmentsViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all().select_related('student')
    serializer_class = EnrollmentSerializer
