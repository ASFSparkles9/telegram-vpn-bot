import asyncio
import logging
from datetime import datetime, timedelta
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger

from handlers.user_handlers import notify_user_subscription_expiring

logger = logging.getLogger(__name__)

class NotificationScheduler:
    def __init__(self):
        self.scheduler = AsyncIOScheduler()
        self.setup_jobs()
    
    def setup_jobs(self):
        """Setup scheduled jobs"""
        # Check expiring subscriptions every 6 hours
        self.scheduler.add_job(
            notify_user_subscription_expiring,
            trigger=IntervalTrigger(hours=6),
            id='check_expiring_subscriptions',
            name='Check expiring subscriptions',
            replace_existing=True
        )
        logger.info("Scheduled job: Check expiring subscriptions every 6 hours")
    
    def start(self):
        """Start the scheduler"""
        self.scheduler.start()
        logger.info("Notification scheduler started")
    
    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
        logger.info("Notification scheduler stopped")

# Global scheduler instance
scheduler = NotificationScheduler()
