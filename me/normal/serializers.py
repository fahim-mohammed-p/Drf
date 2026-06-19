from rest_framework.serializers import ModelSerializer
from .models import students

class studentserial(ModelSerializer):

    class Meta:
        model= students
        fields= '__all__'