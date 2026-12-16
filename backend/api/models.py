from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    cpf = models.CharField(max_length=11, unique=True, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.email or self.user.username


class CompanySettings(models.Model):
    company_name = models.CharField(max_length=200, default='')
    cnpj = models.CharField(max_length=18, blank=True, default='')
    phone = models.CharField(max_length=20, blank=True, default='')
    address = models.CharField(max_length=255, blank=True, default='')
    receipt_message = models.CharField(max_length=255, default='Obrigado pela preferência!')
    require_credit_customer = models.BooleanField(default=True)
    auto_print_receipt = models.BooleanField(default=False)
    notify_low_stock = models.BooleanField(default=True)
    notify_overdue_credit = models.BooleanField(default=True)
    notify_cash_difference = models.BooleanField(default=True)
    require_password_withdrawal = models.BooleanField(default=True)
    lock_inactive_session = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    @classmethod
    def current(cls):
        settings, _ = cls.objects.get_or_create(pk=1)
        return settings
