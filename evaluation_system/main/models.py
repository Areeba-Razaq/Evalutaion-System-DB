from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    batch_year = models.IntegerField()

    def __str__(self):
        return self.name

class CLO(models.Model):
    description = models.TextField()

    def __str__(self):
        return f"CLO {self.id}: {self.description[:30]}"

class Rubric(models.Model):
    clo = models.ForeignKey(CLO, on_delete=models.CASCADE)
    description = models.TextField()

    def __str__(self):
        return self.description

class RubricLevel(models.Model):
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE)
    description = models.CharField(max_length=100)
    score = models.IntegerField()

    def __str__(self):
        return f"{self.description} ({self.score})"

class Assessment(models.Model):
    title = models.CharField(max_length=100)
    total_marks = models.IntegerField()

    def __str__(self):
        return self.title

class Evaluation(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE)
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE)
    level = models.ForeignKey(RubricLevel, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student} - {self.assessment} - {self.level.score}"


class Report(models.Model):
    class Meta:
        verbose_name_plural = "Reports"

    def __str__(self):
        return "Reports Dashboard"