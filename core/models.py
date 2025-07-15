from django.db import models
from django.contrib.auth.models import User

class Connector(models.Model):
    name = models.CharField(max_length=100)
    provider = models.CharField(max_length=100)  # e.g., 'google', 'slack'
    auth_type = models.CharField(max_length=50, choices=[('oauth2', 'OAuth2'), ('api_key', 'API Key')])
    icon_url = models.URLField(blank=True, null=True)

class IntegrationConfig(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    connector = models.ForeignKey(Connector, on_delete=models.CASCADE)
    access_token = models.TextField()
    refresh_token = models.TextField(blank=True, null=True)
    token_expires_at = models.DateTimeField()
    metadata = models.JSONField(default=dict)

class SyncJob(models.Model):
    config = models.ForeignKey(IntegrationConfig, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=[('pending', 'Pending'), ('running', 'Running'), ('success', 'Success'), ('failed', 'Failed')])
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    log = models.TextField(blank=True, null=True)

class MappedData(models.Model):
    job = models.ForeignKey(SyncJob, on_delete=models.CASCADE)
    external_id = models.CharField(max_length=255)
    data = models.JSONField()
    mapped_at = models.DateTimeField(auto_now_add=True)


class UsageLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)
    metadata = models.JSONField(default=dict)
    timestamp = models.DateTimeField(auto_now_add=True)
s
