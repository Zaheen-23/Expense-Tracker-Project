from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Category, Expense, Income

User = get_user_model()

class RegisterSerializer (serializers.ModelSerializer):
    password = serializers.CharField(min_length=6, write_only = True)

    class Meta :
        model = User
        fields = ["id", "username", "email", "password", "phone_number", "city"]

    def create(self, validated_data):
            return User.objects.create_user(**validated_data)

class CategorySerializer(serializers.ModelSerializer):
    class Meta :
        model = Category
        fields = ["id", "name"]        

class IncomeSerializer (serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = ["id", "title", "amount", "date"] 

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ["id","category", "title", "amount", "date"]

