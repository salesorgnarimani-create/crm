from django.db import models

class Contact(models.Model):
    STATUS_CHOICES = [
        ("lead", "سرنخ"),
        ("customer", "مشتری"),
        ("inactive", "غیرفعال"),
    ]

    code = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False,  # جلوگیری از ویرایش دستی
    )

    full_name = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200, blank=True)
    mobile = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="lead",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.code:
            # اول ذخیره کن تا id بگیره
            super().save(*args, **kwargs)
            # حالا که id داره، کد رو بساز
            self.code = f"CUS-{self.id:06d}"
            # فقط فیلد code رو آپدیت کن
            super().save(update_fields=['code'])
        else:
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} - {self.full_name}"
