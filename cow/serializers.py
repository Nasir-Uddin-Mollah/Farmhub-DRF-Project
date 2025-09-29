from rest_framework import serializers
from .models import Cow, Activity, MilkRecord


class CowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cow
        fields = '__all__'


class ActivitySerializer(serializers.ModelSerializer):
    cow_tag = serializers.CharField(source='cow.tag', read_only=True)
    performed_by_name = serializers.CharField(source='performed_by.username', read_only=True)
    
    class Meta:
        model = Activity
        # fields = '__all__'
        fields = ['id', 'type', 'cow', 'cow_tag', 'performed_by', 'performed_by_name', 'note', 'date']


class MilkRecordSerializer(serializers.ModelSerializer):
    cow_tag = serializers.CharField(source='cow.tag', read_only=True)
    recorded_by_name = serializers.CharField(source='recorded_by.username', read_only=True)

    class Meta:
        model = MilkRecord
        # fields = '__all__'
        fields = ['id', 'farm', 'cow', 'cow_tag', 'recorded_by', 'recorded_by_name', 'yield_liters', 'date']
        
    def create(self, validated_data):
        user = self.context['request'].user
        validated_data['recorded_by'] = user
        return super().create(validated_data)