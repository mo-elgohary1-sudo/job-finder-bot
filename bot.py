"""
Job Finder Telegram Bot
Main bot file with handlers and commands
"""

import logging
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, 
    CallbackQueryHandler, ContextTypes, ConversationHandler, filters
)
from config import BOT_TOKEN, JOB_CATEGORIES as CATEGORIES
from database import (
    init_db, add_user, get_user_categories, set_user_categories,
    get_all_active_users, get_new_jobs_for_user, mark_jobs_as_sent,
    add_job, get_user_count, deactivate_user, reactivate_user
)

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Conversation states
SELECTING_CATEGORIES, CONFIRMING = range(2)

# Global tracking for multi-select
user_selections = {}


def get_categories_keyboard(selected=None):
    """Generate inline keyboard for job categories"""
    if selected is None:
        selected = []
    
    keyboard = []
    for cat_id, cat_data in CATEGORIES.items():
        # Create button with checkmark if selected
        prefix = "✅ " if cat_id in selected else "⬜ "
        keyboard.append([InlineKeyboardButton(
            f"{prefix}{cat_data['name']}", 
            callback_data=f"cat_{cat_id}"
        )])
    
    # Add confirm/cancel buttons
    keyboard.append([
        InlineKeyboardButton("✅ تأكيد", callback_data="confirm_categories"),
        InlineKeyboardButton("🔄 إعادة", callback_data="reset_categories")
    ])
    keyboard.append([
        InlineKeyboardButton("❌ إلغاء", callback_data="cancel_selection")
    ])
    
    return InlineKeyboardMarkup(keyboard)


def format_job_message(job):
    """Format a job listing as a message"""
    return f"""
🏢 {job[2]}  |  📍 {job[3]}
💼 {job[1]}
🔗 <a href="{job[4]}">قدم الآن</a>
━━━━━━━━━━━━━━━━━━━━
"""


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    
    # Add user to database
    add_user(user.id, user.username, user.first_name)
    
    welcome_message = f"""
👋 أهلاً {user.first_name}!

أنا بوت البحث عن الوظايف 🎯

اختار المجالات اللي interessieren dich وأنا هبعتلك الوظايف الجديدة كل يوم!
    """
    
    await update.message.reply_text(
        welcome_message,
        parse_mode='HTML'
    )
    
    return await categories_command(update, context)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
📚 <b>أوامر البوت:</b>

/start - بدء استخدام البوت
/help - عرض المساعدة
/categories - تغيير المجالات المفضلة
/myjobs - عرض الوظايف المتاحة حالياً
/unsubscribe - إيقاف الاشتراك
/subscribe - إعادة تفعيل الاشتراك
/status - عرض حالة الاشتراك

━━━━━━━━━━━━━━━━━━━━
💡 كيف يعمل:
1. اختار المجالات اللي تناسبك
2. كل يوم هنتلك وظائف جديدة
3. هنتلك إشعار بالوظايف الجديدة
    """
    
    await update.message.reply_text(help_text, parse_mode='HTML')


async def categories_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show categories selection"""
    user_id = update.effective_user.id
    
    # Initialize or get current selections
    user_selections[user_id] = get_user_categories(str(user_id))
    
    message = "🔍 اختار المجالات اللي تهمك:\n\n(اختار كل اللي يناسبك)"
    
    if update.message:
        await update.message.reply_text(
            message,
            reply_markup=get_categories_keyboard(user_selections[user_id]),
            parse_mode='HTML'
        )
    else:
        query = update.callback_query
        await query.edit_message_text(
            message,
            reply_markup=get_categories_keyboard(user_selections[user_id]),
            parse_mode='HTML'
        )
    
    return SELECTING_CATEGORIES


async def category_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle category selection callbacks"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    data = query.data
    
    if user_id not in user_selections:
        user_selections[user_id] = []
    
    if data.startswith("cat_"):
        cat_id = data.split("_")[1]
        
        if cat_id in user_selections[user_id]:
            user_selections[user_id].remove(cat_id)
        else:
            user_selections[user_id].append(cat_id)
        
        await query.edit_message_reply_markup(
            get_categories_keyboard(user_selections[user_id])
        )
    
    elif data == "confirm_categories":
        if not user_selections.get(user_id):
            await query.answer("❌ اختار مجال واحد على الأقل!", show_alert=True)
            return SELECTING_CATEGORIES
        
        # Save to database
        set_user_categories(user_id, user_selections[user_id])
        
        cat_names = [CATEGORIES[cid]['name'] for cid in user_selections[user_id]]
        
        confirm_text = f"""
✅ <b>تم حفظ اختياراتك!</b>

المجالات المختارة:
{chr(10).join(cat_names)}

📅 هنتلك إشعار بالوظايف الجديدة كل يوم في الساعة 9 صباحاً
        """
        
        await query.edit_message_text(confirm_text, parse_mode='HTML')
        user_selections.pop(user_id, None)
        return ConversationHandler.END
    
    elif data == "reset_categories":
        user_selections[user_id] = []
        await query.edit_message_reply_markup(
            get_categories_keyboard([])
        )
    
    elif data == "cancel_selection":
        user_selections.pop(user_id, None)
        await query.edit_message_text("❌ تم الإلغاء")
        return ConversationHandler.END
    
    return SELECTING_CATEGORIES


async def myjobs_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show current available jobs for user"""
    user_id = update.effective_user.id
    categories = get_user_categories(str(user_id))
    
    if not categories:
        await update.message.reply_text(
            "⚠️ مل тебя ещё нет избранных категорий!\nИспользуй /categories для выбора"
        )
        return
    
    jobs = get_new_jobs_for_user(user_id, categories, limit=5)
    
    if not jobs:
        await update.message.reply_text(
            "🔍 لا توجد وظائف جديدة حالياً.\nسنرسل لك إشعار عند توفر وظائف جديدة!"
        )
        return
    
    message = f"📋 <b>الوظايف المتاحة لك ({len(jobs)}):</b>\n\n"
    
    for job in jobs:
        message += format_job_message(job)
    
    await update.message.reply_text(message, parse_mode='HTML')


async def unsubscribe_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Unsubscribe from notifications"""
    user_id = update.effective_user.id
    deactivate_user(user_id)
    
    await update.message.reply_text(
        "✅ <b>تم إيقاف الاشتراك</b>\n\nستتمكن من إعادة التفعيل لاحقاً باستخدام /subscribe",
        parse_mode='HTML'
    )


async def subscribe_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Re-subscribe to notifications"""
    user_id = update.effective_user.id
    reactivate_user(user_id)
    
    await update.message.reply_text(
        "✅ <b>تم إعادة تفعيل الاشتراك!</b>\n\nستستمر في تلقي الوظايف الجديدة يومياً.",
        parse_mode='HTML'
    )


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user status"""
    user_id = update.effective_user.id
    categories = get_user_categories(str(user_id))
    
    if not categories:
        status_text = """
📊 <b>حالة الاشتراك:</b>

❌ لا توجد مجالات مختارة
استخدم /categories للاختيار
        """
    else:
        cat_names = [CATEGORIES[cid]['name'] for cid in categories]
        status_text = f"""
📊 <b>حالة الاشتراك:</b>

✅ نشط
📅 الإشعارات: يومياً في 9 صباحاً

المجالات المختارة:
{chr(10).join(f"  • {name}" for name in cat_names)}
        """
    
    await update.message.reply_text(status_text, parse_mode='HTML')


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle unknown messages"""
    await update.message.reply_text(
        "🤖 لم أتوافق مع هذا الأمر!\nاستخدم /help لعرض الأوامر المتاحة"
    )


def run_bot():
    """Main function to run the bot"""
    # Initialize database
    init_db()
    
    # Build application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add conversation handler for categories
    categories_conv = ConversationHandler(
        entry_points=[CommandHandler('categories', categories_command)],
        states={
            SELECTING_CATEGORIES: [CallbackQueryHandler(category_callback)]
        },
        fallbacks=[CommandHandler('cancel', lambda u, c: ConversationHandler.END)]
    )
    
    # Add command handlers
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('myjobs', myjobs_command))
    application.add_handler(CommandHandler('unsubscribe', unsubscribe_command))
    application.add_handler(CommandHandler('subscribe', subscribe_command))
    application.add_handler(CommandHandler('status', status_command))
    application.add_handler(categories_conv)
    
    # Handle unknown commands
    application.add_handler(MessageHandler(filters.COMMAND, unknown_command))
    
    # Start polling
    print("🤖 Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    run_bot()