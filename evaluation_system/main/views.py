from django.template.response import TemplateResponse
from .models import Evaluation
from django.db.models import Avg,Count
from django.shortcuts import render

def clo_wise_report(request):
    results = Evaluation.objects.values(
        'student__name', 'rubric__clo__description'
    ).annotate(avg_score=Avg('level__score'))

    context = {
        'title': 'CLO-wise Report',
        'results': results,
    }
    return TemplateResponse(request, 'admin/clo_report.html', context)


# 2. Average score for each student across all assessments
def student_avg_score_report(request):
    results = Evaluation.objects.values('student__name').annotate(
        average_score=Avg('level__score')
    ).order_by('-average_score')
    return render(request, 'admin/student_avg_score_report.html', {'results': results})

# 3. Top-performing students in CLO 1
def top_students_clo1_report(request):
    results = Evaluation.objects.filter(
        rubric__clo__id=1
    ).values('student__name', 'level__score').order_by('-level__score')
    return render(request, 'admin/top_students_clo1_report.html', {'results': results})

# 4. Assessment-wise performance breakdown
def assessment_performance_report(request):
    results = Evaluation.objects.values(
        'assessment__title'
    ).annotate(
        average_score=Avg('level__score'),
        students_evaluated=Count('id')
    ).order_by('assessment__id')
    return render(request, 'admin/assessment_performance_report.html', {'results': results})

# 5. CLO coverage frequency
def clo_coverage_report(request):
    results = Evaluation.objects.values(
        'rubric__clo__description'
    ).annotate(times_assessed=Count('id')).order_by('-times_assessed')
    return render(request, 'admin/clo_coverage_report.html', {'results': results})

# Dashboard view to list all reports
def reports_view(request):
    return render(request, 'admin/reports_dashboard.html')
