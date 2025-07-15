from celery import shared_task
from .models import SyncJob
from django.utils import timezone
@shared_task
def run_sync_job(sync_job_id):
    job = SyncJob.objects.get(id=sync_job_id)
    job.status = 'running'
    job.save()

    # Simulate sync logic here...
    # Fetch from connector API using tokens
    # Save mapped data
    # Handle failures

    job.status = 'success'
    job.finished_at = timezone.now()
    job.save()
