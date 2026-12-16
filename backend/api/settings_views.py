from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import serializers

from .models import CompanySettings


class CompanySettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanySettings
        fields = [
            'company_name', 'cnpj', 'phone', 'address', 'receipt_message',
            'require_credit_customer', 'auto_print_receipt',
            'notify_low_stock', 'notify_overdue_credit', 'notify_cash_difference',
            'require_password_withdrawal', 'lock_inactive_session',
        ]
        extra_kwargs = {
            'company_name': {'required': True, 'allow_blank': False},
        }


class CompanySettingsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        return Response(CompanySettingsSerializer(CompanySettings.current()).data)

    def put(self, request):
        settings = CompanySettings.current()
        serializer = CompanySettingsSerializer(settings, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request):
        settings = CompanySettings.current()
        serializer = CompanySettingsSerializer(settings, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
