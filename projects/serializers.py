from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    
    
    
    
    # validacion por campo
    def validate_title(self, value):
        print(value)
        if len(value) < 3:
            raise serializers.ValidationError("El título es muy corto")
        if "demo" in value.lower():
            raise serializers.ValidationError("El título no puede contener la palabra 'demo'.")
        return value
    
    # validacion general
    def validate(self, data):
        if data['title'] == data['description']:
            raise serializers.ValidationError("El título y la descripción no pueden ser iguales")
        return data
    
    
    
    class Meta:
        model = Project
        fields = '__all__'
        # read_only_fields = ('created_at')