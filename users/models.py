# users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from PIL import Image


class CustomUser(AbstractUser):
    # فیلدهای اضافه
    bio = models.TextField(_('بیوگرافی'), blank=True, null=True)
    profile_image = models.ImageField(_('عکس پروفایل'), upload_to='users/profile/', blank=True, null=True)
    phone = models.CharField(_('تلفن'), max_length=15, blank=True, null=True)
    address = models.TextField(_('آدرس'), blank=True, null=True)

    # شبکه‌های اجتماعی
    website = models.URLField(_('وب‌سایت'), blank=True, null=True)
    github = models.URLField(_('گیت‌هاب'), blank=True, null=True)
    linkedin = models.URLField(_('لینکدین'), blank=True, null=True)
    twitter = models.URLField(_('توییتر'), blank=True, null=True)

    # تنظیمات اضافه
    email_verified = models.BooleanField(_('ایمیل تایید شده'), default=False)
    is_public_profile = models.BooleanField(_('پروفایل عمومی'), default=True)

    # تاریخ‌های اضافه
    last_active = models.DateTimeField(_('آخرین فعالیت'), auto_now=True)

    class Meta:
        verbose_name = _('کاربر')
        verbose_name_plural = _('کاربران')

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        # تغییر سایز عکس پروفایل
        if self.profile_image:
            img = Image.open(self.profile_image.path)
            if img.height > 300 or img.width > 300:
                output_size = (300, 300)
                img.thumbnail(output_size)
                img.save(self.profile_image.path)


class UserActivity(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='activities')
    activity_type = models.CharField(max_length=50)
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('فعالیت کاربر')
        verbose_name_plural = _('فعالیت‌های کاربران')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.activity_type}"


class EmailVerification(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    class Meta:
        verbose_name = _('تاییدیه ایمیل')
        verbose_name_plural = _('تاییدیه‌های ایمیل')

    def __str__(self):
        return f"Verification for {self.user.email}"