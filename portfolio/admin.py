# portfolio/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import *


class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'phone']
    list_display_links = ['name']
    search_fields = ['name', 'title', 'email']

    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('name', 'title', 'profile_image', 'resume_file')
        }),
        ('بیوگرافی', {
            'fields': ('short_bio', 'full_bio')
        }),
        ('اطلاعات تماس', {
            'fields': ('email', 'phone', 'address')
        }),
        ('شبکه‌های اجتماعی', {
            'fields': ('github', 'linkedin', 'twitter', 'telegram'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        # فقط یک رکورد اطلاعات شخصی مجاز است
        if self.model.objects.count() >= 1:
            return False
        return True


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    ordering = ['order']


class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'skill_count']
    list_editable = ['order']
    inlines = [SkillInline]
    ordering = ['order']

    def skill_count(self, obj):
        return obj.skill_set.count()

    skill_count.short_description = 'تعداد مهارت‌ها'


class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'institution', 'start_year', 'end_year', 'current', 'order']
    list_editable = ['order']
    list_filter = ['current', 'institution']
    search_fields = ['degree', 'institution']
    ordering = ['-end_year', '-start_year']

    fieldsets = (
        ('اطلاعات تحصیلی', {
            'fields': ('degree', 'institution', 'description')
        }),
        ('زمان‌بندی', {
            'fields': ('start_year', 'end_year', 'current')
        }),
        ('تنظیمات نمایش', {
            'fields': ('order',)
        }),
    )


class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'start_date', 'end_date', 'current', 'order']
    list_editable = ['order']
    list_filter = ['current', 'company']
    search_fields = ['title', 'company', 'description']
    ordering = ['-start_date']

    fieldsets = (
        ('اطلاعات شغلی', {
            'fields': ('title', 'company', 'description')
        }),
        ('زمان‌بندی', {
            'fields': ('start_date', 'end_date', 'current')
        }),
        ('تنظیمات نمایش', {
            'fields': ('order',)
        }),
    )


class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'featured', 'order', 'created_at', 'project_preview']
    list_editable = ['featured', 'order']
    list_filter = ['category', 'featured', 'created_at']
    search_fields = ['title', 'description', 'technologies']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-featured', 'order', '-created_at']

    fieldsets = (
        ('اطلاعات اصلی پروژه', {
            'fields': ('title', 'slug', 'category', 'featured')
        }),
        ('محتوای پروژه', {
            'fields': ('short_description', 'description', 'image')
        }),
        ('لینک‌ها و تکنولوژی‌ها', {
            'fields': ('technologies', 'project_url', 'github_url')
        }),
        ('تنظیمات نمایش', {
            'fields': ('order',)
        }),
    )

    def project_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return "-"

    project_preview.short_description = 'پیش‌نمایش'


class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'published', 'featured', 'post_preview']
    list_editable = ['published', 'featured']
    list_filter = ['published', 'featured', 'created_at']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-created_at']

    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'slug', 'published', 'featured')
        }),
        ('محتوای مقاله', {
            'fields': ('excerpt', 'content', 'image')
        }),
    )

    def post_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return "-"

    post_preview.short_description = 'پیش‌نمایش'


class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'read']
    list_editable = ['read']
    list_filter = ['read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']
    ordering = ['-created_at']

    fieldsets = (
        ('اطلاعات تماس', {
            'fields': ('name', 'email', 'subject')
        }),
        ('پیام', {
            'fields': ('message',)
        }),
        ('متادیتا', {
            'fields': ('created_at', 'read'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        # امکان افزودن پیام جدید از طریق ادمین وجود ندارد
        return False


# ثبت مدل‌ها در ادمین
admin.site.register(PersonalInfo, PersonalInfoAdmin)
admin.site.register(SkillCategory, SkillCategoryAdmin)
admin.site.register(Education, EducationAdmin)
admin.site.register(Experience, ExperienceAdmin)
admin.site.register(ProjectCategory)
admin.site.register(Project, ProjectAdmin)
admin.site.register(BlogPost, BlogPostAdmin)
admin.site.register(ContactMessage, ContactMessageAdmin)