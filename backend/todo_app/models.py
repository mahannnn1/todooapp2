from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator

class Task(models.Model):
    title = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(1, message="عنوان وظیفه نمی‌تواند خالی باشد"),
            MaxLengthValidator(200, message="عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد")
        ],
        verbose_name="عنوان"
    )
    
    description = models.TextField(
        blank=True, 
        null=True,
        validators=[
            MaxLengthValidator(300, message="توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد")
        ],
        verbose_name="توضیحات"
    )
    
    status = models.BooleanField(default=False, verbose_name="وضعیت انجام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ایجاد")
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='Medium', verbose_name="اولویت")
    class Meta:
        db_table = 'tasks'
        ordering = ['-created_at']
        verbose_name = 'وظیفه'
        verbose_name_plural = 'وظایف'
    
    def __str__(self):
        return self.title