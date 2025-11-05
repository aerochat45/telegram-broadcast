"""
Practical Examples for Telegram Broadcaster
Demonstrates various use cases and scenarios
"""

import asyncio
from telegram_broadcaster import (
    TelegramBroadcaster,
    BroadcastMessage,
    Subscriber,
    BroadcastStats
)


# Configuration
BOT_TOKEN = "7244430377:AAHUjjnEDIOpQamcS4jhISTowT9tDiQIBsg"  # Replace with your actual bot token


async def example_simple_text_broadcast():
    """Example 1: Simple text broadcast to all subscribers"""
    print("\n=== Example 1: Simple Text Broadcast ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", is_subscribed=True),
        Subscriber(chat_id=987654321, username="user2", is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="Hello everyone! This is a simple broadcast message.",
            parse_mode="Markdown"
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


async def example_tagged_broadcast():
    """Example 2: Broadcast to specific tags only"""
    print("\n=== Example 2: Tagged Broadcast (VIP only) ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="vip_user", tags=["vip", "sg"], is_subscribed=True),
        Subscriber(chat_id=987654321, username="regular_user", tags=["sg"], is_subscribed=True),
        Subscriber(chat_id=555555555, username="vip_premium", tags=["vip", "premium"], is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="🌟 *VIP Exclusive Offer*\n\nSpecial discount just for our VIP members!\nUse code: VIP50",
            parse_mode="Markdown"
        )
        
        # Only send to VIP tagged users
        results = await broadcaster.broadcast_to_all(
            subscribers=subscribers,
            message=message,
            filter_tags=["vip"]
        )
        BroadcastStats.print_stats(results)


async def example_broadcast_with_buttons():
    """Example 3: Broadcast with inline buttons"""
    print("\n=== Example 3: Broadcast with Inline Buttons ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", is_subscribed=True),
        Subscriber(chat_id=987654321, username="user2", is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        # Create inline keyboard
        buttons = [
            {"text": "Shop Now", "url": "https://example.com/shop"},
            {"text": "View Deals", "url": "https://example.com/deals"},
            {"text": "Contact Support", "url": "https://example.com/support"}
        ]
        keyboard = broadcaster.create_inline_keyboard(buttons)
        
        message = BroadcastMessage(
            text="🛍️ *November Sale is LIVE!*\n\nGet up to 50% off on selected items.\n\nSale ends in 48 hours!",
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


async def example_broadcast_with_image():
    """Example 4: Broadcast with image"""
    print("\n=== Example 4: Broadcast with Image ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="Check out our new product! 🎉",
            parse_mode="Markdown",
            photo="https://example.com/image.jpg"  # Or use file_id
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


async def example_silent_notification():
    """Example 5: Silent broadcast (no notification sound)"""
    print("\n=== Example 5: Silent Notification ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="📊 *Daily Report*\n\nHere's your daily analytics summary.\n\n• Users: 1,234\n• Revenue: $5,678\n• Orders: 89",
            parse_mode="Markdown",
            disable_notification=True  # Silent delivery
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


async def example_system_announcement():
    """Example 6: System maintenance announcement"""
    print("\n=== Example 6: System Announcement ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", tags=["active"], is_subscribed=True),
        Subscriber(chat_id=987654321, username="user2", tags=["active"], is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="""
⚠️ *Scheduled Maintenance*

Our systems will be undergoing maintenance:

📅 Date: November 5, 2025
🕐 Time: 2:00 AM - 4:00 AM UTC
⏱️ Duration: Approximately 2 hours

During this time, services will be temporarily unavailable. We apologize for any inconvenience.

Thank you for your patience! 🙏
            """.strip(),
            parse_mode="Markdown"
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


async def example_promotional_campaign():
    """Example 7: Full promotional campaign with image and buttons"""
    print("\n=== Example 7: Promotional Campaign ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="john", tags=["premium"], is_subscribed=True),
        Subscriber(chat_id=987654321, username="sarah", tags=["premium", "vip"], is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        buttons = [
            {"text": "🛒 Shop Now", "url": "https://example.com/blackfriday"},
            {"text": "📋 View All Deals", "url": "https://example.com/deals"},
        ]
        keyboard = broadcaster.create_inline_keyboard(buttons)
        
        message = BroadcastMessage(
            text="""
🔥 *BLACK FRIDAY EXCLUSIVE* 🔥

Premium Members Only!

✨ **70% OFF** Everything
🎁 Free Shipping Worldwide
⚡ Limited Time: 24 Hours Only

Use Code: **BF2025**

Don't miss out on the biggest sale of the year! 🎯
            """.strip(),
            parse_mode="Markdown",
            reply_markup=keyboard,
            photo="https://example.com/blackfriday-banner.jpg"
        )
        
        results = await broadcaster.broadcast_to_all(
            subscribers=subscribers,
            message=message,
            filter_tags=["premium"]  # Only premium members
        )
        BroadcastStats.print_stats(results)


async def example_welcome_message():
    """Example 8: Welcome message for new subscribers"""
    print("\n=== Example 8: Welcome Message ===\n")
    
    # Simulating a new subscriber
    new_subscriber = Subscriber(
        chat_id=123456789,
        username="new_user",
        tags=["new"],
        is_subscribed=True
    )
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        buttons = [
            {"text": "📚 Getting Started", "url": "https://example.com/guide"},
            {"text": "💬 Join Community", "url": "https://t.me/yourcommunity"},
        ]
        keyboard = broadcaster.create_inline_keyboard(buttons)
        
        message = BroadcastMessage(
            text="""
👋 *Welcome to Our Community!*

We're thrilled to have you here! 🎉

Here's what you can do:
• 📰 Get latest updates
• 🎁 Exclusive offers & deals
• 💡 Tips and tutorials
• 🎯 Special announcements

Your welcome gift: Use code **WELCOME25** for 25% off your first purchase!

Let's get started! 👇
            """.strip(),
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        
        results = await broadcaster.broadcast_to_all([new_subscriber], message)
        BroadcastStats.print_stats(results)


async def example_multi_region_broadcast():
    """Example 9: Region-specific broadcast"""
    print("\n=== Example 9: Region-Specific Broadcast ===\n")
    
    subscribers = [
        Subscriber(chat_id=123456789, username="sg_user1", tags=["sg", "vip"], is_subscribed=True),
        Subscriber(chat_id=987654321, username="sg_user2", tags=["sg"], is_subscribed=True),
        Subscriber(chat_id=555555555, username="us_user", tags=["us"], is_subscribed=True),
    ]
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="""
🇸🇬 *Singapore Exclusive Event*

Join us for our Singapore launch event!

📅 Date: December 1, 2025
📍 Location: Marina Bay Sands
🎫 Limited seats available

Register now to secure your spot! 🎉
            """.strip(),
            parse_mode="Markdown"
        )
        
        # Only send to Singapore users
        results = await broadcaster.broadcast_to_all(
            subscribers=subscribers,
            message=message,
            filter_tags=["sg"]
        )
        BroadcastStats.print_stats(results)


async def run_all_examples():
    """Run all examples sequentially"""
    print("\n" + "="*60)
    print("TELEGRAM BROADCASTER - PRACTICAL EXAMPLES")
    print("="*60)
    
    # Note: Comment out examples you don't want to run
    await example_simple_text_broadcast()
    await example_tagged_broadcast()
    await example_broadcast_with_buttons()
    # await example_broadcast_with_image()  # Requires valid image URL
    await example_silent_notification()
    await example_system_announcement()
    await example_promotional_campaign()
    await example_welcome_message()
    await example_multi_region_broadcast()
    
    print("\n" + "="*60)
    print("All examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    # Important: Replace BOT_TOKEN with your actual bot token before running
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("\n⚠️  WARNING: Please set your BOT_TOKEN before running examples!\n")
        print("Edit this file and replace 'YOUR_BOT_TOKEN_HERE' with your actual bot token.")
        print("\nTo get a bot token:")
        print("1. Open Telegram and search for @BotFather")
        print("2. Send /newbot and follow the instructions")
        print("3. Copy the token provided\n")
    else:
        # Run all examples
        asyncio.run(run_all_examples())
