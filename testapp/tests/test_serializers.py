from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
            
    def test_calculator_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(self.calculator.result, 10.0)
        
    def test_calculation_serializer_valid_data(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_invalid_operation(self):
        data = {'operation': 'invalid', 'num1': 5.0, 'num2': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_calculation_serializer_invalid_missing_num1(self):
        data = {'operation': 'add', 'num2': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)
    
    def test_calculation_serializer_invalid_missing_num2(self):
        data = {'operation': 'add', 'num1': 3.0}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)