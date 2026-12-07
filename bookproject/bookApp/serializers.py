from rest_framework import serializers
from .models import bookrecord, Bookmodel


class BookrecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = bookrecord
        fields = "__all__"


class BookmodelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookmodel
        fields = "__all__"
