from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('list', views.CowViewSet)
router.register('activities', views.ActivityViewSet)
router.register('milk-records', views.MilkRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
