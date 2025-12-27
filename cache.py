import json
import redis

redis_client = redis.Redis(
    host = "localhost",
    port = 6379,
    decode_responses=True
)

def get(key):
    value = redis_client.get(key)
    return json.loads(value) if value else None

def set(key,value):
    redis_client.set(key,json.dumps(value))

def clear():
    redis_client.flushdb()
