from rest_framework import serializers
from farm.models import Farm


class ReportSerializer(serializers.ModelSerializer):
    total_farmers = serializers.IntegerField()
    total_cows = serializers.IntegerField()
    total_milk = serializers.FloatField()

    class Meta:
        model = Farm
        fields = ["id", "name", "agent", "total_farmers", "total_cows", "total_milk"]
        read_only_fiedls = ['id']
