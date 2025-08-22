from rest_framework import serializers
from .models import System, Process

class ProcessSerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = Process
        fields = ['pid', 'name', 'cpu_percent', 'memory_percent', 'children']

    def get_children(self, obj):
        return ProcessSerializer(obj.children.all(), many=True).data

class SystemSerializer(serializers.ModelSerializer):
    processes = ProcessSerializer(many=True, read_only=True)

    class Meta:
        model = System
        fields = ['id', 'hostname', 'cpu_percent', 'memory_percent', 'total_memory', 'used_memory', 'processes']
