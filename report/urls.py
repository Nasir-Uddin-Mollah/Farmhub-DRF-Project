from django.contrib import admin
from django.urls import path, include
from .views import FarmReportView

urlpatterns = [
    path("", FarmReportView.as_view(), name='reports'),
]
