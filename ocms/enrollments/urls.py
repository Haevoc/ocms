from django.urls import path
from .views import EnrollCourseView, MyCoursesView, CompleteLectureView

urlpatterns = [
    path("enroll/<int:course_id>/", EnrollCourseView.as_view()),
    path("my/", MyCoursesView.as_view()),
    path("progress/<int:lecture_id>/", CompleteLectureView.as_view()),
]