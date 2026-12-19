"""
URL configuration for Expense project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from Tracker.views import(
    CategoryDetailView, CategoryListCreateView, ExpenseDetailView, ExpenseListCreateView, IncomeDetailView, IncomeListCreateView, RegisterView, LogoutView
)

from rest_framework_simplejwt.views import(
    TokenObtainPairView,
    TokenRefreshView,
)
urlpatterns = [
    path('admin/', admin.site.urls),

    path("register/", RegisterView.as_view(), name = "register"),

    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    path("categories/", CategoryListCreateView.as_view(), name="category-list-create"),
    path("categories/<int:pk>", CategoryDetailView.as_view(), name="category-detail"),

    path("incomes/", IncomeListCreateView.as_view(), name="income-list-create"),
    path("incomes/<int:pk>", IncomeDetailView.as_view(), name="income-detail"),

    path("expenses/", ExpenseListCreateView.as_view(), name="expense-list-create"),
    path("expenses/<int:pk>", ExpenseDetailView.as_view(), name="expense-detail"),

    path("logout/", LogoutView.as_view(), name="logout"),

    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),

]
