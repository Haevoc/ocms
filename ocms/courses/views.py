from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Category, Course, Module, Lecture
from .serializers import (
    CategorySerializer,
    CourseSerializer,
    ModuleSerializer,
    LectureSerializer,
)


# CATEGORY
class CategoryCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "ADMIN":
            return Response({"error": "Only admin can create category"}, status=403)

        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)


class CategoryListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        categories = Category.objects.all()
        return Response(CategorySerializer(categories, many=True).data)


# COURSE
class CourseCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "INSTRUCTOR":
            return Response({"error": "Only instructors can create courses"}, status=403)

        data = request.data.copy()
        data["instructor"] = request.user.id

        serializer = CourseSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response({"error": serializer.errors}, status=400)


class CourseListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        courses = Course.objects.filter(is_published=True)
        return Response(CourseSerializer(courses, many=True).data)


class InstructorCoursesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role != "INSTRUCTOR":
            return Response({"error": "Only instructors allowed"}, status=403)

        courses = Course.objects.filter(instructor=request.user)
        return Response(CourseSerializer(courses, many=True).data)


# MODULE
class ModuleCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "INSTRUCTOR":
            return Response({"error": "Only instructors allowed"}, status=403)

        serializer = ModuleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response({"error": serializer.errors}, status=400)


# LECTURE 
class LectureCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "INSTRUCTOR":
            return Response({"error": "Only instructors allowed"}, status=403)

        serializer = LectureSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response({"error": serializer.errors}, status=400)


class ModuleListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, course_id):
        modules = Module.objects.filter(course_id=course_id).order_by("order")
        serializer = ModuleSerializer(modules, many=True)
        return Response(serializer.data)


class LectureListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, module_id):
        lectures = Lecture.objects.filter(module_id=module_id).order_by("order")
        serializer = LectureSerializer(lectures, many=True)
        return Response(serializer.data)


class CourseUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            course = Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response({"error": "Course not found"}, status=404)

        if request.user.role != "INSTRUCTOR" or course.instructor != request.user:
            return Response({"error": "Not allowed"}, status=403)

        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            course = Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response({"error": "Course not found"}, status=404)

        if request.user.role != "INSTRUCTOR" or course.instructor != request.user:
            return Response({"error": "Not allowed"}, status=403)

        course.delete()
        return Response({"message": "Deleted"})
    
class ModuleUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            module = Module.objects.get(id=pk)
        except Module.DoesNotExist:
            return Response({"error":"Module not found"},status=404)

        if module.course.instructor != request.user:
            return Response({"error":"Not allowed"},status=403)

        serializer = ModuleSerializer(module,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response({"error": serializer.errors}, status=400)

    def delete(self,request,pk):
        module = Module.objects.get(id=pk)
        if module.course.instructor != request.user:
            return Response({"error":"Not allowed"},status=403)
        module.delete()
        return Response({"message":"deleted"})
    
class LectureUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        lecture = Lecture.objects.get(id=pk)
        if lecture.module.course.instructor != request.user:
            return Response({"error":"Not allowed"},status=403)

        serializer = LectureSerializer(lecture,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response({"error": serializer.errors}, status=400)

    def delete(self,request,pk):
        lecture = Lecture.objects.get(id=pk)
        if lecture.module.course.instructor != request.user:
            return Response({"error":"Not allowed"},status=403)
        lecture.delete()
        return Response({"message":"deleted"})