from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculator

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'result']

class CalculationSerializer(serializers.Serializer):
    operation = serializers.CharField(max_length=20)
    num1 = serializers.FloatField()
    num2 = serializers.FloatField()

    def validate_operation(self, value):
        valid_operations = ['add', 'subtract', 'multiply', 'divide']
        if value not in valid_operations:
            raise serializers.ValidationError("Invalid operation. Choose from: add, subtract, multiply, divide.")
        return value