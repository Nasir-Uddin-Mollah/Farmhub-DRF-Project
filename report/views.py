from django.shortcuts import render
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Count, Q
from farm.models import Farm
from .serializers import ReportSerializer
from rest_framework import pagination
# Create your views here.


class ReportPagination(pagination.PageNumberPagination):
    page_size = 5
    page_size_query_param = page_size
    max_page_size = 20


class FarmReportView(ListAPIView):
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = ReportPagination

    def get_queryset(self):
        user = self.request.user

        if user.role == "SUPERADMIN":
            farms = Farm.objects.all()
        elif user.role == "AGENT":
            farms = Farm.objects.filter(agent=user)
        else:
            farms = Farm.objects.none()

        return farms.annotate(
            total_farmers=Count("farmers", filter=Q(
                farmers__role='FARMER'), distinct=True),
            total_cows=Count("cows", distinct=True),
            total_milk=Sum("milk_records__yield_liters", distinct=True),
        )

        # report = []
        # for farm in farms:
        #     report.append({
        #         "farm_id": farm.id,
        #         "farm": farm.name,
        #         "agent": farm.agent.username if farm.agent else None,
        #         "total_farmers": farm.total_farmers or 0,
        #         "total_cows": farm.total_cows or 0,
        #         "total_milk": float(farm.total_milk or 0),
        #     })
        # return Response(report)
