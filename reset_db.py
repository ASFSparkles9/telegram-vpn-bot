#!/usr/bin/env python3
"""
Script to reset database
"""
import os
import asyncio
from database.database import init_db

async def reset_database():
    """Drop and recreate all tables"""
    print("🗑️ Сбрасываем базу данных...")
    
    # Get database file path
    db_file = "vpn_bot.db"
    
    # Delete database file
    if os.path.exists(db_file):
        os.remove(db_file)
        print(f"✅ Файл {db_file} удален")
    
    # Recreate database
    await init_db()
    print("✅ База данных пересоздана")

if __name__ == "__main__":
    asyncio.run(reset_database())
