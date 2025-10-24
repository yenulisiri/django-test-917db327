from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='+',
            result=15.7
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 15.7)
        self.assertIsNotNone(calculation.timestamp)  # Check that timestamp is set

    def test_model_string_representation(self):
        calculation = Calculation.objects.create(
            num1=7.3,
            num2=2.1,
            operation='-',
            result=5.2
        )
        self.assertEqual(str(calculation), "7.3 - 2.1 = 5.2")  # Verify the string representation