# Telegram Broadcast System

A comprehensive Python module for sending broadcast messages to Telegram subscribers with advanced features like rate limiting, tag filtering, inline buttons, and detailed statistics.

## Features

✨ **Core Features:**
- Send text, photo, video, and document broadcasts
- Tag-based filtering for targeted messaging
- Inline keyboard buttons support
- Rate limiting to respect Telegram API limits
- Silent notifications option
- Async/await for efficient concurrent sending
- Detailed delivery statistics and reports

## Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Get a Telegram Bot Token:**
   - Open Telegram and search for `@BotFather`
   - Send `/newbot` and follow the instructions
   - Copy the token provided (format: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

## Quick Start

### Basic Text Broadcast

```python
import asyncio
from telegram_broadcaster import TelegramBroadcaster, BroadcastMessage, Subscriber

async def send_broadcast():
    BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # Define subscribers
    subscribers = [
        Subscriber(chat_id=123456789, username="user1", is_subscribed=True),
        Subscriber(chat_id=987654321, username="user2", is_subscribed=True),
    ]
    
    # Create and send broadcast
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        message = BroadcastMessage(
            text="Hello! This is a broadcast message.",
            parse_mode="Markdown"
        )
        
        results = await broadcaster.broadcast_to_all(subscribers, message)
        
        # Print statistics
        from telegram_broadcaster import BroadcastStats
        BroadcastStats.print_stats(results)

# Run
asyncio.run(send_broadcast())
```

## Usage Examples

### 1. Tagged Broadcast (Send to Specific Groups)

```python
subscribers = [
    Subscriber(chat_id=123, tags=["vip", "premium"], is_subscribed=True),
    Subscriber(chat_id=456, tags=["free"], is_subscribed=True),
    Subscriber(chat_id=789, tags=["vip"], is_subscribed=True),
]

async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
    message = BroadcastMessage(
        text="🌟 VIP Exclusive Offer! Get 50% off!"
    )
    
    # Only send to VIP users
    results = await broadcaster.broadcast_to_all(
        subscribers=subscribers,
        message=message,
        filter_tags=["vip"]  # Only users with "vip" tag receive this
    )
```

### 2. Broadcast with Inline Buttons

```python
async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
    # Create buttons
    buttons = [
        {"text": "Visit Website", "url": "https://example.com"},
        {"text": "Contact Us", "url": "https://example.com/contact"}
    ]
    keyboard = broadcaster.create_inline_keyboard(buttons)
    
    message = BroadcastMessage(
        text="Check out our new features! 🎉",
        reply_markup=keyboard
    )
    
    results = await broadcaster.broadcast_to_all(subscribers, message)
```

### 3. Broadcast with Image

```python
message = BroadcastMessage(
    text="🎉 New Product Launch!",
    photo="https://example.com/product.jpg",  # Or use Telegram file_id
    parse_mode="Markdown"
)
```

### 4. Silent Notification

```python
message = BroadcastMessage(
    text="📊 Daily Report: Your analytics are ready.",
    disable_notification=True  # No notification sound
)
```

### 5. Markdown Formatting

```python
message = BroadcastMessage(
    text="""
*Bold text*
_Italic text_
[Link text](https://example.com)
`Code snippet`

**Use double asterisks for bold**
    """,
    parse_mode="Markdown"
)
```

## Data Models

### Subscriber

```python
@dataclass
class Subscriber:
    chat_id: int                    # Telegram chat ID (required)
    username: Optional[str]         # Telegram username
    first_name: Optional[str]       # First name
    last_name: Optional[str]        # Last name
    tags: List[str]                 # Tags for filtering (e.g., ["vip", "sg"])
    is_subscribed: bool = True      # Subscription status
    last_active: Optional[datetime] # Last activity timestamp
```

### BroadcastMessage

```python
@dataclass
class BroadcastMessage:
    text: str                       # Message text (required)
    parse_mode: str = "Markdown"    # "Markdown", "HTML", or None
    photo: Optional[str] = None     # Photo URL or file_id
    video: Optional[str] = None     # Video URL or file_id
    document: Optional[str] = None  # Document URL or file_id
    reply_markup: Optional[Dict]    # Inline keyboard markup
    disable_notification: bool      # Silent delivery
```

## API Methods

### TelegramBroadcaster

#### `__init__(bot_token: str, rate_limit: int = 30)`
Initialize the broadcaster with your bot token and rate limit.

#### `async broadcast_to_all(subscribers, message, filter_tags=None)`
Broadcast a message to multiple subscribers with optional tag filtering.

**Parameters:**
- `subscribers`: List of Subscriber objects
- `message`: BroadcastMessage object
- `filter_tags`: Optional list of tags to filter subscribers

**Returns:** List of DeliveryResult objects

#### `create_inline_keyboard(buttons: List[Dict])`
Create an inline keyboard markup.

**Parameters:**
- `buttons`: List of dicts with 'text' and 'url' or 'callback_data'

**Example:**
```python
buttons = [
    {"text": "Button 1", "url": "https://example.com"},
    {"text": "Button 2", "callback_data": "action_id"}
]
keyboard = broadcaster.create_inline_keyboard(buttons)
```

## Statistics

The `BroadcastStats` class provides detailed statistics about your broadcasts:

```python
from telegram_broadcaster import BroadcastStats

# Calculate stats
stats = BroadcastStats.calculate_stats(results)
print(stats)
# Output:
# {
#     "total_recipients": 100,
#     "successful_deliveries": 98,
#     "failed_deliveries": 2,
#     "success_rate": 98.0,
#     "failure_rate": 2.0
# }

# Or print formatted stats
BroadcastStats.print_stats(results)
```

## Rate Limiting

The broadcaster respects Telegram's rate limits:
- Default: 30 messages per second
- Adjustable via `rate_limit` parameter
- Automatic semaphore-based concurrency control

```python
# Custom rate limit (20 messages per second)
async with TelegramBroadcaster(BOT_TOKEN, rate_limit=20) as broadcaster:
    # Your code here
    pass
```

## Error Handling

The module handles errors gracefully:
- Failed deliveries are logged
- Detailed error messages in DeliveryResult
- Exceptions don't stop the entire broadcast

```python
for result in results:
    if result.status == MessageStatus.FAILED:
        print(f"Failed to send to {result.chat_id}: {result.error_message}")
```

## Best Practices

1. **Use Tag Filtering:** Segment your audience for targeted messaging
2. **Test First:** Send to a test account before broadcasting to all users
3. **Monitor Results:** Check statistics after each broadcast
4. **Respect Users:** Use `disable_notification=True` for non-urgent messages
5. **Rate Limiting:** Don't exceed Telegram's limits (default 30/second is safe)
6. **Error Handling:** Always check delivery results and handle failures

## Common Use Cases

### 1. Welcome Message for New Users
```python
# Send immediately when user subscribes
new_user = Subscriber(chat_id=user_chat_id, tags=["new"], is_subscribed=True)
message = BroadcastMessage(text="Welcome! Use code WELCOME25 for 25% off!")
```

### 2. Promotional Campaign
```python
# Send to all premium users with offer button
filter_tags=["premium"]
buttons = [{"text": "Shop Now", "url": "https://shop.example.com"}]
```

### 3. System Announcement
```python
# Send to all users about maintenance
message = BroadcastMessage(
    text="⚠️ Scheduled maintenance on Nov 5, 2-4 AM UTC",
    disable_notification=True  # Silent notification
)
```

### 4. Region-Specific Event
```python
# Send to users in specific region
filter_tags=["sg"]  # Singapore users only
message = BroadcastMessage(text="🇸🇬 Join our Singapore event!")
```

## Integration with HTML Dashboard

To integrate with the HTML dashboard:

1. Store subscribers in a database (SQLite, PostgreSQL, etc.)
2. Create an API endpoint to trigger broadcasts
3. Queue broadcasts for scheduled sending
4. Store delivery results for the "View" modal

Example Flask integration:

```python
from flask import Flask, request, jsonify
from telegram_broadcaster import TelegramBroadcaster, BroadcastMessage, Subscriber
import asyncio

app = Flask(__name__)

@app.route('/api/broadcast', methods=['POST'])
def send_broadcast():
    data = request.json
    
    # Get subscribers from database
    subscribers = get_subscribers_from_db()
    
    # Create message
    message = BroadcastMessage(
        text=data['text'],
        parse_mode=data.get('parse_mode', 'Markdown')
    )
    
    # Send broadcast
    async def send():
        async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
            results = await broadcaster.broadcast_to_all(subscribers, message)
            return results
    
    results = asyncio.run(send())
    
    return jsonify({"status": "success", "results": len(results)})
```

## Troubleshooting

### "Unauthorized" Error
- Check your bot token is correct
- Ensure the bot is not deleted or banned

### "Chat not found" Error
- User has not started a conversation with your bot
- User has blocked your bot
- Chat ID is incorrect

### Rate Limit Errors
- Reduce the `rate_limit` parameter
- Add delays between broadcasts

## Advanced Configuration

### Custom Session Configuration

```python
import aiohttp

async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
    # Session is automatically managed
    # Custom timeout, headers, etc. can be added to the code
    pass
```

## License

This code is provided as-is for use in your projects.

## Support

For Telegram Bot API documentation, visit:
https://core.telegram.org/bots/api

## Examples

See `examples.py` for comprehensive usage examples including:
- Simple text broadcasts
- Tagged broadcasts
- Broadcasts with buttons
- Image/video broadcasts
- Silent notifications
- System announcements
- Promotional campaigns
- Welcome messages
- Region-specific broadcasts

Run examples:
```bash
python examples.py
```

Remember to set your BOT_TOKEN before running!
