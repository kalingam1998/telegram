from telethon import TelegramClient
import asyncio

api_id = 20911358     # Replace with your API ID
api_hash = "ae2f38fd1cde503539223dce43979162"
phone = "+917008774602"  # Your phone number with country code

client = TelegramClient("always_online", api_id, api_hash)

async def main():
    await client.start(phone)
    while True:
        await client.send_read_acknowledge("me")  # Simulate activity
        print("Keeping online...")
        await asyncio.sleep(50)  # Every 50 seconds

with client:
    client.loop.run_until_complete(main())