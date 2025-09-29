from rest_framework import serializers
from .models import Farm


class FarmSerializer(serializers.ModelSerializer):
    agent_name = serializers.CharField(source='agent.username', read_only=True)

    class Meta:
        model = Farm
        fields = ['id', 'name', 'location', 'agent', 'agent_name']
        read_only_fiedls = ['id']
