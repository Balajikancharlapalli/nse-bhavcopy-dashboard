from rest_framework import serializers

from .models import BhavcopyRecord


class BhavcopyRecordSerializer(serializers.ModelSerializer):

    class Meta:

        model = BhavcopyRecord

        fields = "__all__"