"""
Telegram Broadcast System
A comprehensive module for sending broadcast messages to Telegram subscribers
"""

import asyncio
import logging
from typing import List, Dict, Optional, Union
from datetime import datetime
from dataclasses import dataclass
from enum import Enum

import aiohttp


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MessageStatus(Enum):
    """Status of a message delivery"""
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"
    SCHEDULED = "scheduled"


@dataclass
class Subscriber:
    """Represents a Telegram subscriber"""
    chat_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    tags: List[str] = None
    is_subscribed: bool = True
    last_active: Optional[datetime] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []


@dataclass
class BroadcastMessage:
    """Represents a broadcast message"""
    text: str
    parse_mode: str = "Markdown"
    photo: Optional[str] = None
    video: Optional[str] = None
    document: Optional[str] = None
    reply_markup: Optional[Dict] = None
    disable_notification: bool = False


@dataclass
class DeliveryResult:
    """Result of message delivery to a subscriber"""
    chat_id: int
    status: MessageStatus
    timestamp: datetime
    error_message: Optional[str] = None


class TelegramBroadcaster:
    """
    Main class for handling Telegram broadcast operations
    """
    
    def __init__(self, bot_token: str, rate_limit: int = 30):
        """
        Initialize the broadcaster
        
        Args:
            bot_token: Telegram Bot API token
            rate_limit: Maximum messages per second (default: 30)
        """
        self.bot_token = bot_token
        self.base_url = f"https://api.telegram.org/bot{bot_token}"
        self.rate_limit = rate_limit
        self.session: Optional[aiohttp.ClientSession] = None
        
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
    
    async def send_message(
        self,
        chat_id: int,
        text: str,
        parse_mode: str = "Markdown",
        reply_markup: Optional[Dict] = None,
        disable_notification: bool = False
    ) -> Dict:
        """
        Send a text message to a single chat
        
        Args:
            chat_id: Telegram chat ID
            text: Message text
            parse_mode: Parse mode (Markdown, HTML, or None)
            reply_markup: Inline keyboard markup
            disable_notification: Silent message if True
            
        Returns:
            API response dictionary
        """
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": parse_mode,
            "disable_notification": disable_notification
        }
        
        if reply_markup:
            payload["reply_markup"] = reply_markup
            
        async with self.session.post(url, json=payload) as response:
            return await response.json()
    
    async def send_photo(
        self,
        chat_id: int,
        photo: str,
        caption: Optional[str] = None,
        parse_mode: str = "Markdown",
        reply_markup: Optional[Dict] = None,
        disable_notification: bool = False
    ) -> Dict:
        """
        Send a photo message
        
        Args:
            chat_id: Telegram chat ID
            photo: Photo file_id or URL
            caption: Photo caption
            parse_mode: Parse mode for caption
            reply_markup: Inline keyboard markup
            disable_notification: Silent message if True
            
        Returns:
            API response dictionary
        """
        url = f"{self.base_url}/sendPhoto"
        payload = {
            "chat_id": chat_id,
            "photo": photo,
            "disable_notification": disable_notification
        }
        
        if caption:
            payload["caption"] = caption
            payload["parse_mode"] = parse_mode
            
        if reply_markup:
            payload["reply_markup"] = reply_markup
            
        async with self.session.post(url, json=payload) as response:
            return await response.json()
    
    async def send_video(
        self,
        chat_id: int,
        video: str,
        caption: Optional[str] = None,
        parse_mode: str = "Markdown",
        reply_markup: Optional[Dict] = None,
        disable_notification: bool = False
    ) -> Dict:
        """
        Send a video message
        
        Args:
            chat_id: Telegram chat ID
            video: Video file_id or URL
            caption: Video caption
            parse_mode: Parse mode for caption
            reply_markup: Inline keyboard markup
            disable_notification: Silent message if True
            
        Returns:
            API response dictionary
        """
        url = f"{self.base_url}/sendVideo"
        payload = {
            "chat_id": chat_id,
            "video": video,
            "disable_notification": disable_notification
        }
        
        if caption:
            payload["caption"] = caption
            payload["parse_mode"] = parse_mode
            
        if reply_markup:
            payload["reply_markup"] = reply_markup
            
        async with self.session.post(url, json=payload) as response:
            return await response.json()
    
    async def send_document(
        self,
        chat_id: int,
        document: str,
        caption: Optional[str] = None,
        parse_mode: str = "Markdown",
        reply_markup: Optional[Dict] = None,
        disable_notification: bool = False
    ) -> Dict:
        """
        Send a document
        
        Args:
            chat_id: Telegram chat ID
            document: Document file_id or URL
            caption: Document caption
            parse_mode: Parse mode for caption
            reply_markup: Inline keyboard markup
            disable_notification: Silent message if True
            
        Returns:
            API response dictionary
        """
        url = f"{self.base_url}/sendDocument"
        payload = {
            "chat_id": chat_id,
            "document": document,
            "disable_notification": disable_notification
        }
        
        if caption:
            payload["caption"] = caption
            payload["parse_mode"] = parse_mode
            
        if reply_markup:
            payload["reply_markup"] = reply_markup
            
        async with self.session.post(url, json=payload) as response:
            return await response.json()
    
    async def send_broadcast_message(
        self,
        chat_id: int,
        message: BroadcastMessage
    ) -> DeliveryResult:
        """
        Send a broadcast message to a single subscriber
        
        Args:
            chat_id: Telegram chat ID
            message: BroadcastMessage object
            
        Returns:
            DeliveryResult object
        """
        try:
            # Determine which send method to use based on media type
            if message.photo:
                result = await self.send_photo(
                    chat_id=chat_id,
                    photo=message.photo,
                    caption=message.text,
                    parse_mode=message.parse_mode,
                    reply_markup=message.reply_markup,
                    disable_notification=message.disable_notification
                )
            elif message.video:
                result = await self.send_video(
                    chat_id=chat_id,
                    video=message.video,
                    caption=message.text,
                    parse_mode=message.parse_mode,
                    reply_markup=message.reply_markup,
                    disable_notification=message.disable_notification
                )
            elif message.document:
                result = await self.send_document(
                    chat_id=chat_id,
                    document=message.document,
                    caption=message.text,
                    parse_mode=message.parse_mode,
                    reply_markup=message.reply_markup,
                    disable_notification=message.disable_notification
                )
            else:
                result = await self.send_message(
                    chat_id=chat_id,
                    text=message.text,
                    parse_mode=message.parse_mode,
                    reply_markup=message.reply_markup,
                    disable_notification=message.disable_notification
                )
            
            if result.get("ok"):
                logger.info(f"Message sent successfully to chat_id: {chat_id}")
                return DeliveryResult(
                    chat_id=chat_id,
                    status=MessageStatus.SENT,
                    timestamp=datetime.now()
                )
            else:
                error_msg = result.get("description", "Unknown error")
                logger.error(f"Failed to send message to chat_id {chat_id}: {error_msg}")
                return DeliveryResult(
                    chat_id=chat_id,
                    status=MessageStatus.FAILED,
                    timestamp=datetime.now(),
                    error_message=error_msg
                )
                
        except Exception as e:
            logger.error(f"Exception sending message to chat_id {chat_id}: {str(e)}")
            return DeliveryResult(
                chat_id=chat_id,
                status=MessageStatus.FAILED,
                timestamp=datetime.now(),
                error_message=str(e)
            )
    
    async def broadcast_to_all(
        self,
        subscribers: List[Subscriber],
        message: BroadcastMessage,
        filter_tags: Optional[List[str]] = None
    ) -> List[DeliveryResult]:
        """
        Broadcast a message to multiple subscribers
        
        Args:
            subscribers: List of Subscriber objects
            message: BroadcastMessage to send
            filter_tags: Only send to subscribers with these tags (None = all)
            
        Returns:
            List of DeliveryResult objects
        """
        # Filter subscribers
        filtered_subscribers = [
            sub for sub in subscribers
            if sub.is_subscribed and (
                filter_tags is None or
                any(tag in sub.tags for tag in filter_tags)
            )
        ]
        
        logger.info(f"Broadcasting to {len(filtered_subscribers)} subscribers")
        
        # Send messages with rate limiting
        results = []
        semaphore = asyncio.Semaphore(self.rate_limit)
        
        async def send_with_limit(subscriber: Subscriber):
            async with semaphore:
                result = await self.send_broadcast_message(
                    chat_id=subscriber.chat_id,
                    message=message
                )
                # Small delay to respect rate limits
                await asyncio.sleep(1 / self.rate_limit)
                return result
        
        # Send all messages concurrently with rate limiting
        tasks = [send_with_limit(sub) for sub in filtered_subscribers]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Handle any exceptions from gather
        final_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Task failed: {str(result)}")
                final_results.append(DeliveryResult(
                    chat_id=filtered_subscribers[i].chat_id,
                    status=MessageStatus.FAILED,
                    timestamp=datetime.now(),
                    error_message=str(result)
                ))
            else:
                final_results.append(result)
        
        # Log summary
        successful = sum(1 for r in final_results if r.status == MessageStatus.SENT)
        failed = sum(1 for r in final_results if r.status == MessageStatus.FAILED)
        logger.info(f"Broadcast complete: {successful} sent, {failed} failed")
        
        return final_results
    
    def create_inline_keyboard(
        self,
        buttons: List[Dict[str, str]]
    ) -> Dict:
        """
        Create an inline keyboard markup
        
        Args:
            buttons: List of button dicts with 'text' and 'url' or 'callback_data'
            
        Returns:
            Inline keyboard markup dictionary
            
        Example:
            buttons = [
                {"text": "Visit Website", "url": "https://example.com"},
                {"text": "Get Started", "callback_data": "start"}
            ]
        """
        keyboard = []
        for button in buttons:
            row = []
            if "url" in button:
                row.append({"text": button["text"], "url": button["url"]})
            elif "callback_data" in button:
                row.append({"text": button["text"], "callback_data": button["callback_data"]})
            keyboard.append(row)
        
        return {"inline_keyboard": keyboard}
    
    async def get_subscribers_from_updates(
        self,
        limit: int = 100,
        offset: Optional[int] = None
    ) -> List[Subscriber]:
        """
        Get subscribers dynamically from recent bot updates/interactions
        
        This method fetches recent updates (messages, commands, etc.) and extracts
        unique chat IDs from users who have interacted with the bot.
        
        Args:
            limit: Maximum number of updates to fetch (1-100)
            offset: Identifier of the first update to be returned (for pagination)
            
        Returns:
            List of Subscriber objects with unique chat IDs
        """
        url = f"{self.base_url}/getUpdates"
        params = {
            "limit": min(max(limit, 1), 100),  # Clamp between 1 and 100
        }
        if offset:
            params["offset"] = offset
            
        subscribers_dict = {}  # Use dict to ensure uniqueness by chat_id
        
        try:
            async with self.session.get(url, params=params) as response:
                data = await response.json()
                
                if data.get("ok"):
                    updates = data.get("result", [])
                    logger.info(f"Fetched {len(updates)} updates")
                    
                    for update in updates:
                        # Extract chat information from different update types
                        chat = None
                        
                        if "message" in update:
                            chat = update["message"].get("chat")
                            from_user = update["message"].get("from")
                        elif "edited_message" in update:
                            chat = update["edited_message"].get("chat")
                            from_user = update["edited_message"].get("from")
                        elif "callback_query" in update:
                            callback_query = update["callback_query"]
                            if "message" in callback_query:
                                chat = callback_query["message"].get("chat")
                            else:
                                # Callback query without message (e.g., from inline messages)
                                continue
                            from_user = callback_query.get("from")
                        elif "channel_post" in update:
                            chat = update["channel_post"].get("chat")
                            from_user = None
                        elif "edited_channel_post" in update:
                            chat = update["edited_channel_post"].get("chat")
                            from_user = None
                        else:
                            continue
                        
                        if chat and chat.get("id"):
                            chat_id = chat["id"]
                            
                            # Skip bots and groups/channels (optional - you may want to include them)
                            chat_type = chat.get("type", "")
                            if chat_type == "private" and chat_id not in subscribers_dict:
                                # Create subscriber from chat and user info
                                subscriber = Subscriber(
                                    chat_id=chat_id,
                                    username=from_user.get("username") if from_user else None,
                                    first_name=from_user.get("first_name") if from_user else chat.get("first_name"),
                                    last_name=from_user.get("last_name") if from_user else chat.get("last_name"),
                                    is_subscribed=True
                                )
                                subscribers_dict[chat_id] = subscriber
                else:
                    error_msg = data.get("description", "Unknown error")
                    logger.error(f"Failed to get updates: {error_msg}")
                    
        except Exception as e:
            logger.error(f"Exception getting updates: {str(e)}")
            
        subscribers = list(subscribers_dict.values())
        logger.info(f"Extracted {len(subscribers)} unique subscribers")
        return subscribers
    
    async def get_subscribers_from_file(self, file_path: str) -> List[Subscriber]:
        """
        Load subscribers from a JSON file
        
        Args:
            file_path: Path to JSON file containing subscriber data
            
        Returns:
            List of Subscriber objects
            
        Example JSON format:
        [
            {
                "chat_id": 123456789,
                "username": "user1",
                "first_name": "John",
                "tags": ["vip"],
                "is_subscribed": true
            }
        ]
        """
        import json
        subscribers = []
        
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                for item in data:
                    subscriber = Subscriber(
                        chat_id=item.get("chat_id"),
                        username=item.get("username"),
                        first_name=item.get("first_name"),
                        last_name=item.get("last_name"),
                        tags=item.get("tags", []),
                        is_subscribed=item.get("is_subscribed", True)
                    )
                    subscribers.append(subscriber)
            logger.info(f"Loaded {len(subscribers)} subscribers from {file_path}")
        except FileNotFoundError:
            logger.warning(f"Subscriber file {file_path} not found")
        except Exception as e:
            logger.error(f"Error loading subscribers from file: {str(e)}")
            
        return subscribers


class BroadcastStats:
    """Calculate and display broadcast statistics"""
    
    @staticmethod
    def calculate_stats(results: List[DeliveryResult]) -> Dict:
        """
        Calculate statistics from broadcast results
        
        Args:
            results: List of DeliveryResult objects
            
        Returns:
            Dictionary with statistics
        """
        total = len(results)
        sent = sum(1 for r in results if r.status == MessageStatus.SENT)
        failed = sum(1 for r in results if r.status == MessageStatus.FAILED)
        
        return {
            "total_recipients": total,
            "successful_deliveries": sent,
            "failed_deliveries": failed,
            "success_rate": (sent / total * 100) if total > 0 else 0,
            "failure_rate": (failed / total * 100) if total > 0 else 0
        }
    
    @staticmethod
    def print_stats(results: List[DeliveryResult]):
        """Print formatted statistics"""
        stats = BroadcastStats.calculate_stats(results)
        
        print("\n" + "="*50)
        print("BROADCAST STATISTICS")
        print("="*50)
        print(f"Total Recipients:       {stats['total_recipients']}")
        print(f"Successful Deliveries:  {stats['successful_deliveries']}")
        print(f"Failed Deliveries:      {stats['failed_deliveries']}")
        print(f"Success Rate:           {stats['success_rate']:.2f}%")
        print(f"Failure Rate:           {stats['failure_rate']:.2f}%")
        print("="*50 + "\n")


# Example usage
async def main():
    """Example usage of the TelegramBroadcaster"""
    
    # Initialize broadcaster with your bot token
    BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # Create sample subscribers
    subscribers = [
        Subscriber(chat_id=123456789, username="john_t", tags=["vip", "sg"], is_subscribed=True),
        Subscriber(chat_id=987654321, username="mei_88", tags=["test"], is_subscribed=True),
        Subscriber(chat_id=555555555, username="sarah_j", tags=["premium", "vip"], is_subscribed=True),
    ]
    
    # Create inline keyboard buttons
    buttons = [
        {"text": "Visit Website", "url": "https://example.com"},
        {"text": "Learn More", "url": "https://example.com/learn"}
    ]
    
    # Create broadcast message
    async with TelegramBroadcaster(BOT_TOKEN) as broadcaster:
        keyboard = broadcaster.create_inline_keyboard(buttons)
        
        message = BroadcastMessage(
            text="🎉 Welcome to our community!\n\nWe're excited to have you here. Check out our special promo code: **WELCOME25**\n\nValid for 7 days on your first purchase.",
            parse_mode="Markdown",
            reply_markup=keyboard,
            disable_notification=False
        )
        
        # Send broadcast
        results = await broadcaster.broadcast_to_all(
            subscribers=subscribers,
            message=message,
            filter_tags=None  # Send to all, or specify tags like ["vip", "premium"]
        )
        
        # Display statistics
        BroadcastStats.print_stats(results)
        
        # Get detailed results
        for result in results:
            if result.status == MessageStatus.FAILED:
                print(f"Failed to send to {result.chat_id}: {result.error_message}")


if __name__ == "__main__":
    # Run the example
    asyncio.run(main())
