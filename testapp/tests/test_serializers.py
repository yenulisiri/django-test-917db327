from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        valid_data = {
            'num1': 20.0,
            'num2': 10.0,
            'operation': '+',
            'result': 30.0
        }
        serializer = CalculationSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        try:
            serializer.save()
        except Exception as e:
            self.fail(f"Saving serializer data raised an exception: {e}")

        self.assertEqual(Calculation.objects.count(), 1)

    def test_serializer_invalid_data(self):
        invalid_data = {
            'num1': 'abc',
            'num2': 10.0,
            'operation': '+',
            'result': 30.0
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors) # Check for 'num1' error

        invalid_data_missing_field = {
            'num2': 10.0,
            'operation': '+',
            'result': 30.0
        }
        serializer = CalculationSerializer(data=invalid_data_missing_field)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)