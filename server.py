import requests
from flask import Flask, request, Response
import cache
import config

app = Flask(__name__)

def make_cache_key():
    return f"{request.method}: {request.full_path}"

@app.route('/', defaults = {"path":""}, methods=["GET","POST","PUT","DELETE","PATCH"])
@app.route('/<path:path>', methods=["GET","POST","PUT","DELETE","PATCH"])
def proxy(path):

    target_url = f"{config.ORIGIN}/{path}"
    if request.query_string:
        target_url += f"?{request.query_string.decode()}"

    cache_key = make_cache_key()
    cached = cache.get(cache_key)

    if cached:
        resp = Response(cached["body"], status=cached["status"])
        for k,v in cached["headers"].items():
            resp.headers[k]=v
            
        resp.headers["X-cache"]="HIT"
        return resp
    
    origin_resp = requests.request(
        method = request.method,
        url = target_url,
        headers = {k:v for k,v in request.headers if k.lower()!="host"},
        data = request.get_data(),
        allow_redirects= False
    )
    payload = {
        "status": origin_resp.status_code,
        "headers": dict(origin_resp.headers),
        "body": origin_resp.text
    }

    cache.set(cache_key,payload)

    resp = Response(origin_resp.text,status=origin_resp.status_code)
    for k,v in origin_resp.headers.items():
        resp.headers[k] = v
    resp.headers["X-cache"]="MISS"
    return resp