# portfolio/models.py
from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField


class PersonalInfo(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام کامل")
    title = models.CharField(max_length=200, verbose_name="عنوان شغلی")
    short_bio = models.TextField(verbose_name="بیوگرافی کوتاه")
    full_bio = RichTextField(verbose_name="بیوگرافی کامل")
    email = models.EmailField(verbose_name="ایمیل")
    phone = models.CharField(max_length=15, verbose_name="تلفن")
    address = models.TextField(verbose_name="آدرس")
    profile_image = models.ImageField(upload_to='profile/', verbose_name="عکس پروفایل")
    resume_file = models.FileField(upload_to='resume/', blank=True, verbose_name="فایل رزومه")

    # شبکه‌های اجتماعی
    github = models.URLField(blank=True, verbose_name="گیت‌هاب")
    linkedin = models.URLField(blank=True, verbose_name="لینکدین")
    twitter = models.URLField(blank=True, verbose_name="توییتر")
    telegram = models.URLField(blank=True, verbose_name="تلگرام")

    class Meta:
        verbose_name = "اطلاعات شخصی"
        verbose_name_plural = "اطلاعات شخصی"

    def __str__(self):
        return self.name


class SkillCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "دسته‌بندی مهارت"
        verbose_name_plural = "دسته‌بندی مهارت‌ها"
        ordering = ['order']

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام مهارت")
    percentage = models.IntegerField(verbose_name="درصد تسلط")
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, verbose_name="دسته‌بندی")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت‌ها"
        ordering = ['category__order', 'order']

    def __str__(self):
        return f"{self.name} - {self.percentage}%"


class Education(models.Model):
    degree = models.CharField(max_length=200, verbose_name="مقطع تحصیلی")
    institution = models.CharField(max_length=200, verbose_name="مرکز آموزشی")
    start_year = models.IntegerField(verbose_name="سال شروع")
    end_year = models.IntegerField(verbose_name="سال پایان", null=True, blank=True)
    current = models.BooleanField(default=False, verbose_name="در حال تحصیل")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "تحصیلات"
        verbose_name_plural = "تحصیلات"
        ordering = ['-end_year', '-start_year']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان شغلی")
    company = models.CharField(max_length=200, verbose_name="شرکت")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پایان")
    current = models.BooleanField(default=False, verbose_name="شغل فعلی")
    description = RichTextField(verbose_name="توضیحات")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        verbose_name = "سابقه کاری"
        verbose_name_plural = "سوابق کاری"
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.title} at {self.company}"


class ProjectCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(unique=True, verbose_name="اسلاگ")

    class Meta:
        verbose_name = "دسته‌بندی پروژه"
        verbose_name_plural = "دسته‌بندی پروژه‌ها"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان پروژه")
    slug = models.SlugField(unique=True, verbose_name="اسلاگ")
    description = RichTextField(verbose_name="توضیحات")
    short_description = models.TextField(verbose_name="توضیحات کوتاه")
    image = models.ImageField(upload_to='projects/', verbose_name="تصویر")
    technologies = models.CharField(max_length=300, verbose_name="تکنولوژی‌ها")
    project_url = models.URLField(blank=True, verbose_name="آدرس پروژه")
    github_url = models.URLField(blank=True, verbose_name="آدرس گیت‌هاب")
    category = models.ForeignKey(ProjectCategory, on_delete=models.CASCADE, verbose_name="دسته‌بندی")
    featured = models.BooleanField(default=False, verbose_name="پروژه ویژه")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"
        ordering = ['-featured', 'order', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'slug': self.slug})


class BlogPost(models.Model):
    title = models.CharField(max_length=300, verbose_name="عنوان")
    slug = models.SlugField(unique=True, verbose_name="اسلاگ")
    content = RichTextField(verbose_name="محتوا")
    excerpt = models.TextField(verbose_name="چکیده")
    image = models.ImageField(upload_to='blog/', verbose_name="تصویر")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاریخ بروزرسانی")
    published = models.BooleanField(default=False, verbose_name="منتشر شده")
    featured = models.BooleanField(default=False, verbose_name="مقاله ویژه")

    class Meta:
        verbose_name = "مقاله بلاگ"
        verbose_name_plural = "مقالات بلاگ"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'slug': self.slug})


class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    subject = models.CharField(max_length=200, verbose_name="موضوع")
    message = models.TextField(verbose_name="پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")
    read = models.BooleanField(default=False, verbose_name="خوانده شده")

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"
