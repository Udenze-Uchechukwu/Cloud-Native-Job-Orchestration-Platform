from prometheus_client import Counter, Gauge, Histogram

from app.queue import JOB_QUEUE_KEY, RETRY_QUEUE_KEY, redis_client

jobs_completed_total = Counter(
    "jobs_completed_total", "Jobs that reached a terminal state", ["status"]
)

job_duration_seconds = Histogram(
    "job_duration_seconds", "Time spent executing a single job attempt"
)

queue_depth = Gauge("queue_depth", "Current number of jobs waiting in a queue", ["queue"])


def collect_queue_depth() -> None:
    """Refresh the queue_depth gauge from Redis directly — called on each /metrics scrape,
    not incremented/decremented by the app, since it's a snapshot of current state."""
    queue_depth.labels(queue="main").set(redis_client.llen(JOB_QUEUE_KEY))
    queue_depth.labels(queue="retry").set(redis_client.zcard(RETRY_QUEUE_KEY))
