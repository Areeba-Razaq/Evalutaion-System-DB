from django.contrib import admin
from .models import Student, CLO, Rubric, RubricLevel, Assessment, Evaluation
from django.urls import path
from django.template.response import TemplateResponse
from .models import Report
from .views import clo_wise_report  # import your view logic

admin.site.register(Student)
admin.site.register(CLO)
admin.site.register(Rubric)
admin.site.register(RubricLevel)
admin.site.register(Assessment)
admin.site.register(Evaluation)

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('', self.admin_site.admin_view(self.reports_view)),
            path('clo-report/', self.admin_site.admin_view(clo_wise_report), name='clo_report_admin'),
        ]
        return custom_urls + urls

    def reports_view(self, request):
        context = dict(
            self.admin_site.each_context(request),
        )
        return TemplateResponse(request, "admin/reports_dashboard.html", context)