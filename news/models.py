from django.db import models
from django.utils import timezone

class NewsArticle(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان الخبر")
    content = models.TextField(verbose_name="محتوى الخبر")
    image = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="صورة الخبر")
    author = models.CharField(max_length=100, verbose_name="الكاتب")
    published_date = models.DateTimeField(default=timezone.now, verbose_name="تاريخ النشر")
    is_published = models.BooleanField(default=True, verbose_name="منشور")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "خبر"
        verbose_name_plural = "الأخبار"
        ordering = ['-published_date']

    def __str__(self):
        return self.title

