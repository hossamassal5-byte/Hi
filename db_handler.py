"""
MongoDB Handler - إدارة قاعدة البيانات السحابية
"""

import os
import json
import hashlib
from datetime import datetime

# محاولة استيراد MongoDB
try:
    from pymongo import MongoClient
    from pymongo.errors import ServerSelectionTimeoutError, ConnectionFailure
    MONGO_AVAILABLE = True
except ImportError:
    MONGO_AVAILABLE = False
    print("⚠️ PyMongo not available, using local JSON storage")

class MongoDBHandler:
    def __init__(self):
        self.client = None
        self.db = None
        self.connected = False
        if MONGO_AVAILABLE:
            self._connect()
        else:
            print("⚠️ Running in local mode (no MongoDB)")
    
    def _connect(self):
        """الاتصال بـ MongoDB"""
        MONGODB_URI = os.getenv('MONGODB_URI', '')
        if not MONGODB_URI:
            print("⚠️ No MONGODB_URI found, using local storage")
            return
        
        try:
            self.client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
            self.client.admin.command('ping')
            self.db = self.client['omar_host_db']
            self.connected = True
            print("✅ Connected to MongoDB")
        except Exception as e:
            print(f"⚠️ MongoDB connection failed: {e}")
            self.connected = False
    
    def load_db(self):
        """تحميل البيانات"""
        if not self.connected:
            return self._load_local_db()
        # ... باقي الكود
    
    def _load_local_db(self):
        """استخدام التخزين المحلي"""
        db_file = os.path.join(os.path.dirname(__file__), "db.json")
        default_db = {
            "users": {
                "zaem": {
                    "password": hashlib.sha256("zaemzaem#1#2".encode()).hexdigest(),
                    "is_admin": True,
                    "created_at": str(datetime.now()),
                    "max_servers": 100,
                    "expiry_days": 3650
                }
            },
            "servers": {},
            "logs": []
        }
        if os.path.exists(db_file):
            try:
                with open(db_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return default_db

db_handler = MongoDBHandler()