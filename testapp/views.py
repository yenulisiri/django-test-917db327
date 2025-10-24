from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API View for performing basic calculator operations.
    """

    def post(self, request):
        """
        Performs the calculation based on the data provided in the request.
        """
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')
        operation = request.data.get('operation')

        if not all([num1, num2, operation]):
            return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        result = None
        try:
            if operation == 'add':
                result = num1 + num2
                operator_symbol = '+'
            elif operation == 'subtract':
                result = num1 - num2
                operator_symbol = '-'
            elif operation == 'multiply':
                result = num1 * num2
                operator_symbol = '*'
            elif operation == 'divide':
                if num2 == 0:
                    return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
                operator_symbol = '/'
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            calculation = Calculation.objects.create(
                num1=num1,
                num2=num2,
                operation=operator_symbol,
                result=result
            )
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def get(self, request):
        """
        Retrieves the last calculation performed.
        """
        last_calculation = Calculation.objects.last()
        if last_calculation:
            serializer = CalculationSerializer(last_calculation)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"message": "No calculations performed yet."}, status=status.HTTP_204_NO_CONTENT)

    def delete(self, request):
        """
        Clears all calculation history.
        """
        Calculation.objects.all().delete()
        return Response({"message": "Calculation history cleared."}, status=status.HTTP_204_NO_CONTENT)