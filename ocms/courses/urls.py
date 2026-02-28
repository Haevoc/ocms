from django.urls import path
from .views import *

urlpatterns = [
    path("categories/", CategoryListView.as_view()),
    path("categories/create/", CategoryCreateView.as_view()),

    path("", CourseListView.as_view()),
    path("create/", CourseCreateView.as_view()),
    path("instructor/", InstructorCoursesView.as_view()),

    path("<int:pk>/", CourseUpdateDeleteView.as_view()),

    path("modules/create/", ModuleCreateView.as_view()),
    path("lectures/create/", LectureCreateView.as_view()),

    path("modules/<int:pk>/edit/", ModuleUpdateDeleteView.as_view()),
    path("lectures/<int:pk>/edit/", LectureUpdateDeleteView.as_view()),

    path("<int:course_id>/modules/", ModuleListView.as_view()),
    path("modules/<int:module_id>/lectures/", LectureListView.as_view()),
]