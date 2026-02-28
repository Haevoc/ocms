from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from .models import Enrollment, LectureProgress
from .serializers import EnrollmentSerializer
from courses.models import Course, Lecture


# ENROLL IN COURSE
class EnrollCourseView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, course_id):

        if request.user.role != "STUDENT":
            return Response({"error": "Only students can enroll"}, status=403)

        try:
            course = Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            return Response({"error": "Course not found"}, status=404)

        enrollment, created = Enrollment.objects.get_or_create(
            student=request.user,
            course=course
        )

        if not created:
            return Response({"message": "Already enrolled"})

        return Response({"message": "Enrolled successfully"})


# MY COURSES
class MyCoursesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != "STUDENT":
            return Response({"error": "Only students allowed"}, status=403)

        enrollments = Enrollment.objects.filter(student=request.user)
        return Response(EnrollmentSerializer(enrollments, many=True).data)


# MARK LECTURE COMPLETE
class CompleteLectureView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, lecture_id):

        if request.user.role != "STUDENT":
            return Response({"error": "Only students allowed"}, status=403)

        try:
            lecture = Lecture.objects.get(id=lecture_id)
        except Lecture.DoesNotExist:
            return Response({"error": "Lecture not found"}, status=404)

        enrollment = Enrollment.objects.filter(
            student=request.user,
            course=lecture.module.course
        ).first()

        if not enrollment:
            return Response({"error": "You are not enrolled in this course"}, status=403)

        progress, _ = LectureProgress.objects.get_or_create(
            enrollment=enrollment,
            lecture=lecture
        )

        progress.completed = True
        progress.completed_at = timezone.now()
        progress.save()

        return Response({"message": "Lecture marked complete"})