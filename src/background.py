from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from sqlalchemy.orm import Session
from .database import SessionLocal
from .crud import run_daily_increment

scheduler: BackgroundScheduler | None = None

def _job():
    db: Session = SessionLocal()
    try:
        run_daily_increment(db, amount=5)
    finally:
        db.close()

def start_scheduler():
    global scheduler
    if scheduler and scheduler.running:
        return
    scheduler = BackgroundScheduler(timezone="UTC")
    scheduler.add_job(_job, CronTrigger(hour=0, minute=0))
    scheduler.start()

def shutdown_scheduler():
    global scheduler
    if scheduler and scheduler.running:
        scheduler.shutdown(wait=False)
