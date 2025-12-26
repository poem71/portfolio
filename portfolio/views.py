# portfolio/views.py
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from .models import *


def home(request):
    context = {
        'personal_info': PersonalInfo.objects.first(),
        'skills': Skill.objects.all(),
        'featured_projects': Project.objects.filter(featured=True)[:6],
        'recent_posts': BlogPost.objects.filter(published=True)[:3],
        'experiences': Experience.objects.all()[:4],
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    personal_info = PersonalInfo.objects.first()
    skills = Skill.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skill_set').all()

    context = {
        'personal_info': personal_info,
        'skills': skills,
        'skill_categories': skill_categories,
        'educations': Education.objects.all(),
        'experiences': Experience.objects.all(),
    }
    return render(request, 'portfolio/about.html', context)


def resume(request):
    context = {
        'personal_info': PersonalInfo.objects.first(),
        'educations': Education.objects.all(),
        'experiences': Experience.objects.all(),
        'skills': Skill.objects.all(),
        'skill_categories': SkillCategory.objects.prefetch_related('skill_set').all(),
    }
    return render(request, 'portfolio/resume.html', context)


def portfolio(request):
    category_filter = request.GET.get('category', '')

    projects = Project.objects.all()

    if category_filter:
        projects = projects.filter(category__slug=category_filter)

    categories = ProjectCategory.objects.all()

    context = {
        'personal_info': PersonalInfo.objects.first(),
        'projects': projects,
        'categories': categories,
        'selected_category': category_filter,
    }
    return render(request, 'portfolio/portfolio.html', context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    related_projects = Project.objects.filter(
        category=project.category
    ).exclude(id=project.id)[:3]

    context = {
        'personal_info': PersonalInfo.objects.first(),
        'project': project,
        'related_projects': related_projects,
    }
    return render(request, 'portfolio/project_detail.html', context)


def blog(request):
    posts = BlogPost.objects.filter(published=True)

    # فیلتر بر اساس دسته‌بندی (اگر اضافه کردی)
    category_filter = request.GET.get('category', '')
    if category_filter:
        posts = posts.filter(categories__slug=category_filter)

    # جستجو
    search_query = request.GET.get('search', '')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(excerpt__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    # صفحه‌بندی
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'personal_info': PersonalInfo.objects.first(),
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'portfolio/blog.html', context)


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    recent_posts = BlogPost.objects.filter(published=True).exclude(id=post.id)[:3]

    context = {
        'personal_info': PersonalInfo.objects.first(),
        'post': post,
        'recent_posts': recent_posts,
    }
    return render(request, 'portfolio/blog_detail.html', context)


def contact(request):
    personal_info = PersonalInfo.objects.first()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(request, 'پیام شما با موفقیت ارسال شد! به زودی با شما تماس می‌گیرم.')
            return redirect('contact')
        else:
            messages.error(request, 'لطفا تمام فیلدها را پر کنید.')

    context = {
        'personal_info': personal_info,
    }
    return render(request, 'portfolio/contact.html', context)






