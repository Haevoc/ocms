from rest_framework import serializers
from .models import Enrollment, LectureProgress


class EnrollmentSerializer(serializers.ModelSerializer):
    course_title = serializers.ReadOnlyField(source="course.title")

    class Meta:
        model = Enrollment
        fields = ["id", "course", "course_title", "status", "enrolled_at"]


class LectureProgressSerializer(serializers.ModelSerializer):
    lecture_title = serializers.ReadOnlyField(source="lecture.title")

    class Meta:
        model = LectureProgress
        fields = ["id", "lecture", "lecture_title", "completed", "completed_at"]