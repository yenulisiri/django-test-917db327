from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator_api') # Use the name from urls.py
            
    def test_get_endpoint(self):
        Calculation.objects.create(num1=5.0, num2=2.0, operation='+', result=7.0)
        
        response = self.client.get(self.calculator_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        self.assertEqual(response.data['num1'], 5.0)
        self.assertEqual(response.data['num2'], 2.0)
        self.assertEqual(response.data['operation'], '+')
        self.assertEqual(response.data['result'], 7.0)
    
    def test_get_endpoint_no_calculations(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(response.data, {'message': 'No calculations performed yet.'})

    def test_post_endpoint_addition(self):
        data = {'num1': 10.5, 'num2': 20.3, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 10.5)
        self.assertEqual(response.data['num2'], 20.3)
        self.assertEqual(response.data['operation'], '+')
        self.assertEqual(response.data['result'], 30.8)

        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 20.3)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 30.8)

    def test_post_endpoint_subtraction(self):
        data = {'num1': 0.0, 'num2': -5.75, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['num1'], 0.0)
        self.assertEqual(response.data['num2'], -5.75)
        self.assertEqual(response.data['operation'], '-')
        self.assertEqual(response.data['result'], 5.75) # 0 - (-5.75) = 5.75

        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.num1, 0.0)
        self.assertEqual(calculation.num2, -5.75)
        self.assertEqual(calculation.operation, '-')
        self.assertEqual(calculation.result, 5.75)
        
    def test_post_endpoint_invalid_operand(self):
        data = {'num1': 'abc', 'num2': 15.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_missing_operand(self):
         data = {'num1': 7.8, 'operation': 'add'}
         response = self.client.post(self.calculator_url, data, format='json')

         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertEqual(response.data['error'], 'Missing parameters')
         self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Division by zero')
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiplication(self):
         data = {'num1': 12.34, 'num2': 5.67, 'operation': 'multiply'}
         response = self.client.post(self.calculator_url, data, format='json')

         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
         self.assertEqual(response.data['num1'], 12.34)
         self.assertEqual(response.data['num2'], 5.67)
         self.assertEqual(response.data['operation'], '*')
         self.assertEqual(round(response.data['result'], 4), 69.9778)

         self.assertEqual(Calculation.objects.count(), 1)
         calculation = Calculation.objects.first()
         self.assertEqual(calculation.num1, 12.34)
         self.assertEqual(calculation.num2, 5.67)
         self.assertEqual(calculation.operation, '*')
         self.assertEqual(round(calculation.result, 4), 69.9778)
    
    def test_post_endpoint_zero_multiplication(self):
         data = {'num1': -10.5, 'num2': 0.0, 'operation': 'multiply'}
         response = self.client.post(self.calculator_url, data, format='json')

         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
         self.assertEqual(response.data['num1'], -10.5)
         self.assertEqual(response.data['num2'], 0.0)
         self.assertEqual(response.data['operation'], '*')
         self.assertEqual(response.data['result'], 0.0)

         self.assertEqual(Calculation.objects.count(), 1)
         calculation = Calculation.objects.first()
         self.assertEqual(calculation.num1, -10.5)
         self.assertEqual(calculation.num2, 0.0)
         self.assertEqual(calculation.operation, '*')
         self.assertEqual(calculation.result, 0.0)

    def test_delete_endpoint(self):
        Calculation.objects.create(num1=5.0, num2=2.0, operation='+', result=7.0)
        Calculation.objects.create(num1=10.0, num2=3.0, operation='-', result=7.0)

        response = self.client.delete(self.calculator_url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        self.assertEqual(Calculation.objects.count(), 0)