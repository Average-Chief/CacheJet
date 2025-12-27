# 🚀 CacheJet — Redis-Powered Caching Proxy

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Flask-Proxy%20Server-black?style=for-the-badge&logo=flask">
  <img src="https://img.shields.io/badge/Redis-Caching-red?style=for-the-badge&logo=redis">
  <img src="https://img.shields.io/badge/Status-Working-success?style=for-the-badge">
</p>

<p align="center">
  <img src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExcjluOGNzZ25udDFzZ3JiZ2kyNXJ1cG9xMWRpNjY5aDdpcmRibnpjciZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/2c07pca6jSiD6/giphy.gif" alt="gif" height="505" width="300"/>
</p>

A lightweight **HTTP caching proxy server** built with Flask and Redis.  
It forwards incoming requests to an origin server, caches responses, and serves cached data on repeated requests for faster performance.



## ✨ Features
- Acts as a **reverse proxy**
- Redis-backed response caching
- CLI-based startup
- Cache hit/miss handling
- Transparent request forwarding



## ⚙️ Usage

### Start Redis on WSL (Ubuntu)
```
sudo service redis-server start
```
### Install the Requirements
```
pip install -r requirements.txt
```
### Run the proxy
```
python cli.py --port 3000 --origin https://dummyjson.com
```
### Test in CMD
```
curl -L http://localhost:3000/products
```

## 🧠 How It Works
The proxy sits **between the client and the origin server** and acts as a middleman for HTTP requests.

### Step-by-Step
1. A client sends a request to the proxy  
   (e.g. `GET /products`)

2. The proxy generates a **cache key** using the HTTP method and request path.

3. The proxy checks Redis:
   - **Cache HIT** → returns the cached response immediately
   - **Cache MISS** → forwards the request to the origin server

4. On a cache miss:
   - The proxy fetches the response from the origin
   - Stores the response (status, headers, body) in Redis
   - Returns the response to the client

5. Subsequent identical requests are served directly from Redis,
   reducing latency and load on the origin server.

### Key Idea
> The proxy does not generate data — it **forwards requests and controls responses**.

Caching works because the proxy sits in the middle and can decide
whether to **serve from cache or forward to the origin**.

## 📦 Tech Stack

- Python
- Flask
- Redis
- Requests
- Argparse

## 🧹 Clear Cache
```
python cli.py --clear-cache
```

## 📌 Notes

- Designed for learning and experimentation
- Uses Flask development server (not production-ready)

Project Inspiration: https://roadmap.sh/projects/caching-server