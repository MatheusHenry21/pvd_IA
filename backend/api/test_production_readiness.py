"""Release requirements: failures identify blockers for real deployment."""
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient


class ProductionReadinessTests(TestCase):
    def setUp(self):
        self.admin = get_user_model().objects.create_user(
            username='release-admin', email='release@example.com',
            password='Release!Strong982', is_staff=True,
        )
        self.client = APIClient()
        self.client.force_authenticate(self.admin)

    @override_settings(DEBUG=True)
    def test_products_require_login_even_in_development(self):
        response = APIClient().get('/api/produtos/')
        self.assertIn(response.status_code, (401, 403))

    def test_password_change_revokes_old_token(self):
        token = Token.objects.create(user=self.admin)
        old_session = APIClient()
        old_session.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        response = self.client.patch(f'/api/users/{self.admin.pk}/', {'password': 'NewRelease!Strong739'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(old_session.get('/api/users/').status_code, 401)

    def test_admin_reports_load_and_reject_invalid_dates(self):
        for path in ('/api/vendas/relatorio/', '/api/vendas/relatorio/produtos/', '/api/vendas/relatorio/crediario/', '/api/caixa/relatorio/'):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)
                self.assertEqual(self.client.get(path, {'period': 'custom', 'from': '2026-01-20', 'to': '2026-01-01'}).status_code, 400)
        self.assertEqual(self.client.get('/api/produtos/estoque/').status_code, 200)
        self.assertEqual(self.client.get('/api/dashboard/').status_code, 200)
