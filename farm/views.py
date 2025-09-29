from django.shortcuts import render
from rest_framework import viewsets, pagination
from .models import Farm
from .serializers import FarmSerializer
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsSuperAdmin, IsAgent, ReadOnly
# Create your views here.


class FarmPagination(pagination.PageNumberPagination):
    page_size = 5
    page_size_query_param = page_size
    max_page_size = 20


class FarmViewSet(viewsets.ModelViewSet):
    queryset = Farm.objects.all()
    serializer_class = FarmSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = FarmPagination

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [IsAuthenticated()]
        if self.action == "create":
            return [(IsSuperAdmin | IsAgent)()]
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsSuperAdmin()]
        return [IsAuthenticated()]

    # def get_permissions(self):
    #     if self.request.method in ['GET']:
    #         return [IsAuthenticated(), ReadOnly()]
    #     if self.request.user.role == 'SUPERADMIN':
    #         return [IsSuperAdmin()]
    #     if self.request.user.role == 'AGENT':
    #         return [IsAgent()]
    #     return [ReadOnly()]

    def get_queryset(self):
        user = self.request.user
        if user.role == "SUPERADMIN":
            return Farm.objects.all()
        if user.role == "AGENT":
            return Farm.objects.filter(agent=user)
        return Farm.objects.none()
