from django.db import models
from django.utils import timezone

class Donation(models.Model):
    DONATION_TYPES = [
        ('money', 'تبرع مالي'),
        ('goods', 'تبرع عيني'),
        ('volunteer', 'تطوع'),
    ]

    donor_name = models.CharField(max_length=100, verbose_name="اسم المتبرع")
    donor_email = models.EmailField(verbose_name="البريد الإلكتروني")
    donor_phone = models.CharField(max_length=20, blank=True, verbose_name="رقم الهاتف")
    donation_type = models.CharField(max_length=20, choices=DONATION_TYPES, verbose_name="نوع التبرع")
    amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="المبلغ")
    description = models.TextField(blank=True, verbose_name="وصف التبرع")
    project = models.ForeignKey('projects.Project', on_delete=models.SET_NULL, blank=True, null=True, verbose_name="المشروع")
    donation_date = models.DateTimeField(default=timezone.now, verbose_name="تاريخ التبرع")
    is_anonymous = models.BooleanField(default=False, verbose_name="تبرع مجهول")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "تبرع"
        verbose_name_plural = "التبرعات"
        ordering = ['-donation_date']

    def __str__(self):
        return f"{self.donor_name} - {self.get_donation_type_display()}"

