# AgriCare/server/redis.py

import redis.asyncio as redis_asyncio
from server.config import Config

redis = redis_asyncio.from_url(Config.REDIS_URL, decode_responses=True)
