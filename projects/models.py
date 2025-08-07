from django.db import models
from django.utils import timezone

class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name="صورة المشروع")
    target_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="المبلغ المطلوب")
    raised_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="المبلغ المجمع")
    start_date = models.DateTimeField(default=timezone.now, verbose_name="تاريخ البداية")
    end_date = models.DateTimeField(verbose_name="تاريخ النهاية")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "مشروع"
        verbose_name_plural = "المشاريع"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def progress_percentage(self):
        if self.target_amount > 0:
            return min((self.raised_amount / self.target_amount) * 100, 100)
        return 0

