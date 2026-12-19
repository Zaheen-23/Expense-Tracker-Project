from django.contrib import admin
from .models import Category, Income, Expense, User
# from django.contrib.auth.models import User

admin.site.register(User)
admin.site.register(Category)
admin.site.register(Expense)
admin.site.register(Income)
