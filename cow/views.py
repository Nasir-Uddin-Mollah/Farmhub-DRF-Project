from django.shortcuts import render
from rest_framework import viewsets, pagination
from .models import Cow, Activity, MilkRecord
from .serializers import CowSerializer, ActivitySerializer, MilkRecordSerializer
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsSuperAdmin, IsAgent, IsFarmer, ReadOnly
# Create your views here.


class AllPagination(pagination.PageNumberPagination):
    page_size = 5
    page_size_query_param = page_size
    max_page_size = 20


class CowViewSet(viewsets.ModelViewSet):
    queryset = Cow.objects.all()
    serializer_class = CowSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = AllPagination

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [IsAuthenticated()]
        if self.action == "create":
            return [IsFarmer()]
        if self.action in ["update", "partial_update", "destroy"]:
            return [(IsSuperAdmin | IsAgent)()]
        return [IsAuthenticated()]

    # def get_permissions(self):
    #     if self.request.method in ['GET']:
    #         return [IsAuthenticated(), ReadOnly()]
    #     if self.request.user.role == 'SUPERADMIN':
    #         return [IsSuperAdmin()]
    #     if self.request.user.role == 'AGENT':
    #         return [IsAgent()]
    #     if self.request.user.role == 'FARMER':
    #         return [IsFarmer()]
    #     return [ReadOnly()]

    def get_queryset(self):
        user = self.request.user
        if user.role == "SUPERADMIN":
            return Cow.objects.all()
        if user.role == "AGENT":
            return Cow.objects.filter(farm__agent=user)
        if user.role == "FARMER":
            return Cow.objects.filter(owner=user)
        return Cow.objects.none()


class ActivityViewSet(viewsets.ModelViewSet):
    queryset = Activity.objects.all()
    serializer_class = ActivitySerializer
    permission_classes = [IsAuthenticated]
    pagination_class = AllPagination

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [IsAuthenticated()]
        if self.action == "create":
            return [(IsFarmer | IsAgent)()]
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsSuperAdmin()]
        return [IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        if user.role == "SUPERADMIN":
            return Activity.objects.all()
        if user.role == "AGENT":
            return Activity.objects.filter(cow__farm__agent=user)
        if user.role == "FARMER":
            return Activity.objects.filter(performed_by=user)
        return Activity.objects.none()

    def perform_create(self, serializer):
        serializer.save(performed_by=self.request.user)


class MilkRecordViewSet(viewsets.ModelViewSet):
    queryset = MilkRecord.objects.all()
    serializer_class = MilkRecordSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = AllPagination

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [IsAuthenticated()]
        if self.action == "create":
            return [IsFarmer()]
        if self.action in ["update", "partial_update", "destroy"]:
            return [(IsSuperAdmin | IsAgent)()]
        return [IsAuthenticated()]

    # def get_permissions(self):
    #     if self.request.method in ['GET']:
    #         return [IsAuthenticated(), ReadOnly()]
    #     if self.request.user.role == 'SUPERADMIN':
    #         return [IsSuperAdmin()]
    #     if self.request.user.role == 'AGENT':
    #         return [IsAgent()]
    #     if self.request.user.role == 'FARMER':
    #         return [IsFarmer()]
    #     return [ReadOnly()]

    def get_queryset(self):
        user = self.request.user
        if user.role == "SUPERADMIN":
            return MilkRecord.objects.all()
        if user.role == "AGENT":
            return MilkRecord.objects.filter(farm__agent=user)
        if user.role == "FARMER":
            return MilkRecord.objects.filter(recorded_by=user)
        return MilkRecord.objects.none()
