"""
Notification Scheduler
Handles daily job notifications to users
"""

import logging
import time
from datetime import datetime, timedelta
from telegram import Bot
from config import BOT_TOKEN, CATEGORIES, MAX_JOBS_PER_NOTIFICATION
from database import (
    get_all_active_users, get_new_jobs_for_user, 
    mark_jobs_as_sent, add_job, get_user_count, get_user_categories
)
from scraper import scrape_all_jobs, scrape_category_jobs

logger = logging.getLogger(__name__)

# Initialize bot
bot = Bot(token=BOT_TOKEN)


def format_job_message(job):
    """Format a job listing as a message"""
    # job tuple: (id, job_id, title, company, location, url, source, category, posted_date, scraped_at)
    return f"""
🏢 {job[3]}  |  📍 {job[4]}
💼 {job[2]}
🔗 <a href="{job[5]}">قدم الآن</a>
━━━━━━━━━━━━━━━━━━━━
"""


def send_jobs_to_user(user_id, jobs):
    """Send job notifications to a user"""
    if not jobs:
        return 0
    
    total_sent = 0
    
    # Send in batches
    batch_size = 5
    for i in range(0, len(jobs), batch_size):
        batch = jobs[i:i+batch_size]
        
        message = f"🔔 <b>وظايف جديدة لك! ({len(jobs)} وظيفة)</b>\n\n"
        
        for job in batch:
            message += format_job_message(job)
        
        message += "\n\n📌 استخدم /myjobs لمشاهدة المزيد"
        
        try:
            bot.send_message(
                chat_id=user_id,
                text=message,
                parse_mode='HTML',
                disable_web_page_preview=True
            )
            total_sent += len(batch)
            time.sleep(1)  # Be respectful
        except Exception as e:
            logger.error(f"Failed to send to user {user_id}: {e}")
    
    return total_sent


def scrape_and_save_jobs():
    """Scrape jobs and save to database"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] 🔍 Starting job scrape...")
    
    all_jobs = scrape_all_jobs()
    saved_count = 0
    
    for job in all_jobs:
        if add_job(job):
            saved_count += 1
    
    print(f"   ✅ Saved {saved_count} new jobs (total scraped: {len(all_jobs)})")
    return saved_count


def send_daily_notifications():
    """Send daily notifications to all active users"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] 📤 Sending daily notifications...")
    
    users = get_all_active_users()
    total_users = len(users)
    notified_count = 0
    
    if total_users == 0:
        print("   ℹ️ No active users to notify")
        return 0
    
    for user_data in users:
        user_id = user_data[0]
        notification_time = user_data[1]
        categories_str = user_data[2]
        
        if not categories_str:
            continue
        
        # Parse categories
        categories = categories_str.split(',')
        
        # Get new jobs for user
        jobs = get_new_jobs_for_user(user_id, categories, limit=MAX_JOBS_PER_NOTIFICATION)
        
        if jobs:
            sent = send_jobs_to_user(user_id, jobs)
            notified_count += 1
            
            # Mark jobs as sent
            job_ids = [job[1] for job in jobs]  # job_id is index 1
            mark_jobs_as_sent(user_id, job_ids)
            
            print(f"   → User {user_id}: {sent} jobs")
            time.sleep(1)
    
    print(f"   ✅ Notified {notified_count}/{total_users} users")
    return notified_count


def scrape_category_for_user(user_id, category_id):
    """Scrape and send jobs for a specific category"""
    jobs = scrape_category_jobs(category_id)
    saved_jobs = []
    
    for job in jobs:
        if add_job(job):
            saved_jobs.append(job)
    
    if saved_jobs:
        send_jobs_to_user(user_id, saved_jobs)
        job_ids = [job['job_id'] for job in saved_jobs]
        mark_jobs_as_sent(user_id, job_ids)
    
    return len(saved_jobs)


def run_scheduled_tasks():
    """Main scheduler loop"""
    print("🤖 Notification scheduler started!")
    print("   Press Ctrl+C to stop")
    
    # Track last scrape time
    last_scrape = datetime.min
    scrape_interval = timedelta(hours=6)  # Scrape every 6 hours
    
    while True:
        now = datetime.now()
        
        # Check if it's time to scrape new jobs
        if now - last_scrape >= scrape_interval:
            scrape_and_save_jobs()
            last_scrape = now
        
        # Check for scheduled notifications (9 AM daily)
        current_hour = now.strftime('%H:%M')
        
        # Get all users and send notifications if it's their scheduled time
        users = get_all_active_users()
        for user_data in users:
            user_id = user_data[0]
            user_time = user_data[1] or '09:00'
            
            if current_hour == user_time:
                categories = get_user_categories(str(user_id))
                if categories:
                    jobs = get_new_jobs_for_user(user_id, categories, limit=MAX_JOBS_PER_NOTIFICATION)
                    if jobs:
                        send_jobs_to_user(user_id, jobs)
                        job_ids = [job[1] for job in jobs]
                        mark_jobs_as_sent(user_id, job_ids)
                        time.sleep(1)
        
        # Sleep for 1 minute before checking again
        time.sleep(60)


def send_test_notification(user_id):
    """Send a test notification to a specific user"""
    test_message = """
🧪 <b>اختبار البوت</b>

إذا وصلتك هذه الرسالة، فالبوت يعمل بشكل صحيح! ✅
    """
    
    bot.send_message(
        chat_id=user_id,
        text=test_message,
        parse_mode='HTML'
    )


if __name__ == '__main__':
    # Run scheduler
    run_scheduled_tasks()