from rest_framework import serializers
from .models import Category, Course, Module, Lecture
from accounts.models import User


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class CourseSerializer(serializers.ModelSerializer):
    instructor_email = serializers.ReadOnlyField(source="instructor.email")
    category_name = serializers.ReadOnlyField(source="category.name")

    class Meta:
        model = Course
        fields = [
            "id",
            "title",
            "description",
            "price",
            "level",
            "instructor",
            "instructor_email",
            "category",
            "category_name",
            "is_published",
            "created_at",
        ]


class ModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Module
        fields = "__all__"


class LectureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lecture
        fields = "__all__"