"""
Database connection module using Motor (async MongoDB driver).

Windows asyncio fix:
Python 3.8+ on Windows uses ProactorEventLoop by default, which breaks
Motor's SSL/TLS handling with MongoDB Atlas. We switch to SelectorEventLoop
at import time via WindowsSelectorEventLoopPolicy.

The mongodb+srv:// scheme enables TLS automatically — no extra SSL params needed.
"""
import asyncio
import sys

# Fix for Motor SSL on Python 3.8+ Windows:
# ProactorEventLoop (default on Windows) breaks Motor's TLS stack.
# SelectorEventLoop handles SSL correctly.
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import motor.motor_asyncio
import gridfs
from pymongo import MongoClient
from app.config import MONGODB_URI, DB_NAME

# Async client for FastAPI endpoints (mongodb+srv:// handles TLS automatically)
async_client = motor.motor_asyncio.AsyncIOMotorClient(MONGODB_URI)
async_db = async_client[DB_NAME]

# Collections
users_collection = async_db["users"]
scans_collection = async_db["scans"]

# Sync client for GridFS (pymongo)
sync_client = MongoClient(MONGODB_URI)
sync_db = sync_client[DB_NAME]
fs = gridfs.GridFS(sync_db)


async def init_db():
    """Create indexes for fast lookups. Called at startup."""
    await users_collection.create_index("email", unique=True)
    await scans_collection.create_index("user_id")
    print("MongoDB indexes initialized.")
