# users/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.views.decorators.http import require_POST
from .forms import (
    CustomUserCreationForm, CustomAuthenticationForm,
    ProfileUpdateForm, PasswordChangeCustomForm
)
from .models import CustomUser, UserActivity


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            # ایجاد فعالیت کاربر
            UserActivity.objects.create(
                user=user,
                activity_type='REGISTER',
                description='ثبت نام جدید',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )

            # لاگین خودکار بعد از ثبت‌نام
            login(request, user)

            messages.success(
                request,
                _('ثبت‌نام با موفقیت انجام شد! خوش آمدید {}').format(user.get_full_name() or user.username)
            )

            # ارسال به صفحه پروفایل
            return redirect('users:profile')
    else:
        form = CustomUserCreationForm()

    return render(request, 'users/register.html', {
        'form': form,
        'title': 'ثبت‌نام'
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)

                # ایجاد فعالیت کاربر
                UserActivity.objects.create(
                    user=user,
                    activity_type='LOGIN',
                    description='ورود به سیستم',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')
                )

                next_url = request.GET.get('next', 'home')
                messages.success(request, _('خوش آمدید {}!').format(user.get_full_name() or user.username))
                return redirect(next_url)
    else:
        form = CustomAuthenticationForm()

    return render(request, 'users/login.html', {
        'form': form,
        'title': 'ورود'
    })


@login_required
def logout_view(request):
    # ایجاد فعالیت کاربر
    UserActivity.objects.create(
        user=request.user,
        activity_type='LOGOUT',
        description='خروج از سیستم',
        ip_address=request.META.get('REMOTE_ADDR'),
        user_agent=request.META.get('HTTP_USER_AGENT', '')
    )

    logout(request)
    messages.success(request, _('با موفقیت خارج شدید.'))
    return redirect('home')


@login_required
def profile_view(request):
    user = request.user

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()

            # ایجاد فعالیت کاربر
            UserActivity.objects.create(
                user=user,
                activity_type='PROFILE_UPDATE',
                description='بروزرسانی پروفایل',
                ip_address=request.META.get('REMOTE_ADDR')
            )

            messages.success(request, _('پروفایل با موفقیت بروزرسانی شد.'))
            return redirect('users:profile')
    else:
        form = ProfileUpdateForm(instance=user)

    return render(request, 'users/profile.html', {
        'form': form,
        'user': user,
        'title': 'پروفایل من'
    })


@login_required
def password_change_view(request):
    if request.method == 'POST':
        form = PasswordChangeCustomForm(request.user, request.POST)
        if form.is_valid():
            user = request.user
            new_password = form.cleaned_data.get('new_password1')
            user.set_password(new_password)
            user.save()

            # بروزرسانی session برای جلوگیری از logout
            update_session_auth_hash(request, user)

            # ایجاد فعالیت کاربر
            UserActivity.objects.create(
                user=user,
                activity_type='PASSWORD_CHANGE',
                description='تغییر رمز عبور',
                ip_address=request.META.get('REMOTE_ADDR')
            )

            messages.success(request, _('رمز عبور شما با موفقیت تغییر کرد.'))
            return redirect('users:profile')
    else:
        form = PasswordChangeCustomForm(request.user)

    return render(request, 'users/password_change.html', {
        'form': form,
        'title': 'تغییر رمز عبور'
    })


@login_required
def activities_view(request):
    activities = UserActivity.objects.filter(user=request.user)[:50]

    return render(request, 'users/activities.html', {
        'activities': activities,
        'title': 'فعالیت‌های من'
    })


def public_profile_view(request, username):
    user = get_object_or_404(CustomUser, username=username, is_public_profile=True)

    return render(request, 'users/public_profile.html', {
        'profile_user': user,
        'title': f'پروفایل {user.get_full_name() or user.username}'
    })


@require_POST
@login_required
def delete_account_view(request):
    user = request.user
    username = user.username

    # ایجاد فعالیت قبل از حذف
    UserActivity.objects.create(
        user=user,
        activity_type='ACCOUNT_DELETED',
        description='حذف حساب کاربری',
        ip_address=request.META.get('REMOTE_ADDR')
    )

    # لاگاوت کاربر
    logout(request)

    # حذف کاربر
    user.delete()

    messages.success(request, _('حساب کاربری شما با موفقیت حذف شد.'))
    return redirect('home')