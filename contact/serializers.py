from rest_framework import serializers
from .models import ContactMessage


class ContactMessageSerializer(serializers.ModelSerializer):
    """
    Write-only serializer for contact form submissions.
    Sensitive fields (is_read, created_at) are not exposed to the API consumer.
    """

    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message']
        # id is read-only so the client can confirm the created record
        read_only_fields = ['id']
