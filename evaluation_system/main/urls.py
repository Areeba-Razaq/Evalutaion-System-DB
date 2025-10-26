from django.urls import path
from . import views

app_name = "main"

urlpatterns = [
    path('reports/clo/', views.clo_wise_report, name='clo_report'),
    path('reports/student-avg/', views.student_avg_score_report, name='student_avg_score_report'),
    path('reports/top-clo1/', views.top_students_clo1_report, name='top_students_clo1_report'),
    path('reports/assessment-performance/', views.assessment_performance_report, name='assessment_performance_report'),
    path('reports/clo-coverage/', views.clo_coverage_report, name='clo_coverage_report'),
    path('report/', views.reports_view, name='reports_dashboard'),
]
