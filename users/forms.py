# users/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from django.contrib.auth import password_validation
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        label=_('ایمیل'),
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@domain.com',
            'dir': 'ltr'
        })
    )

    password1 = forms.CharField(
        label=_('رمز عبور'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'رمز عبور قوی وارد کنید',
            'dir': 'ltr'
        }),
        help_text=password_validation.password_validators_help_text_html(),
    )

    password2 = forms.CharField(
        label=_('تکرار رمز عبور'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'رمز عبور را تکرار کنید',
            'dir': 'ltr'
        }),
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام کاربری',
                'dir': 'ltr'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام',
                'dir': 'rtl'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام خانوادگی',
                'dir': 'rtl'
            }),
        }
        labels = {
            'username': _('نام کاربری'),
            'first_name': _('نام'),
            'last_name': _('نام خانوادگی'),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise ValidationError(_('این ایمیل قبلاً ثبت شده است.'))
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 3:
            raise ValidationError(_('نام کاربری باید حداقل ۳ کاراکتر باشد.'))
        return username


class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        label=_('نام کاربری یا ایمیل'),
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام کاربری یا ایمیل خود را وارد کنید',
            'dir': 'ltr'
        })
    )

    password = forms.CharField(
        label=_('رمز عبور'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'رمز عبور خود را وارد کنید',
            'dir': 'ltr'
        })
    )


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            'first_name', 'last_name', 'email', 'phone', 'address',
            'bio', 'profile_image', 'website', 'github',
            'linkedin', 'twitter', 'is_public_profile'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'dir': 'rtl'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'dir': 'rtl'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'dir': 'rtl'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'dir': 'rtl'
            }),
            'website': forms.URLInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'github': forms.URLInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'linkedin': forms.URLInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'twitter': forms.URLInput(attrs={
                'class': 'form-control',
                'dir': 'ltr'
            }),
            'is_public_profile': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'is_public_profile': _('پروفایل عمومی (قابل مشاهده برای دیگران)'),
        }


class PasswordChangeCustomForm(forms.Form):
    old_password = forms.CharField(
        label=_('رمز عبور فعلی'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'dir': 'ltr'
        })
    )

    new_password1 = forms.CharField(
        label=_('رمز عبور جدید'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'dir': 'ltr'
        }),
        help_text=password_validation.password_validators_help_text_html(),
    )

    new_password2 = forms.CharField(
        label=_('تکرار رمز عبور جدید'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'dir': 'ltr'
        })
    )

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        if not self.user.check_password(old_password):
            raise ValidationError(_('رمز عبور فعلی نادرست است.'))
        return old_password

    def clean(self):
        cleaned_data = super().clean()
        new_password1 = cleaned_data.get('new_password1')
        new_password2 = cleaned_data.get('new_password2')

        if new_password1 and new_password2 and new_password1 != new_password2:
            raise ValidationError(_('رمزهای عبور جدید با هم مطابقت ندارند.'))

        return cleaned_data