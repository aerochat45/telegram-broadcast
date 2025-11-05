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
    
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        # Get subscribers dynamically from recent bot interactions
        print("Fetching subscribers from recent bot interactions...")
        subscribers = await broadcaster.get_subscribers_from_updates(limit=100)
        
        if not subscribers:
            print("⚠️  No subscribers found!")
            print("   Make sure your bot has received some messages from users.")
            print("   Try sending a message to your bot first, then run this again.")
            return
        
        print(f"✓ Found {len(subscribers)} subscriber(s)")
        for sub in subscribers:
            name = sub.first_name or sub.username or f"Chat ID {sub.chat_id}"
            print(f"  - {name} (ID: {sub.chat_id})")
        
        message = BroadcastMessage(
            text="Hello everyone! This is a simple broadcast message.",
            parse_mode="Markdown"
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        BroadcastStats.print_stats(results)


if __name__ == "__main__":
    asyncio.run(example_simple_text_broadcast())