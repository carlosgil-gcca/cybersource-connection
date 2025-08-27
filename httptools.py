import base64, hashlib, json, os, hmac, requests
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

MERCHANT_ID = os.getenv("MERCHANT_ID")
KEY_ID = os.getenv("KEY_ID")
SECRET_KEY_B64 = os.getenv("SECRET_KEY_B64")
BASE_URL = os.getenv("CYBS_BASE_URL", "https://apitest.cybersource.com")

def get_rfc1123_date():
    return datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S GMT")

def get_sha256_b64(data: bytes) -> str:
    hash_bytes = hashlib.sha256(data).digest() 
    return base64.b64encode(hash_bytes).decode()

def get_body_bytes(data: bytes):
    data_str = json.dumps(data, separators=(',', ':'))
    return data_str.encode()

def sign(data: bytes):
    secret_bytes = base64.b64decode(SECRET_KEY_B64)
    signature = hmac.new(secret_bytes, data, hashlib.sha256).digest()
    return base64.b64encode(signature).decode()

def headers(body: str, request_target: str):
    digest = f"SHA-256={body}"
    date = get_rfc1123_date()
    host = "apitest.cybersource.com"
    key_headers = "host v-c-date request-target digest v-c-merchant-id"
    headers_request =  (
        f"host: {host}\n"
        f"v-c-date: {date}\n"
        f"request-target: {request_target}\n"
        f"digest: {digest}\n"
        f"v-c-merchant-id: {MERCHANT_ID}"
    )
    signature = sign(headers_request.encode())
    updated_headers = {
        "host": host,
        "v-c-date": date,
        "digest": digest,
        "v-c-merchant-id": MERCHANT_ID,
        "Content-Type": "application/json",
        "Signature": (
            f'keyid="{KEY_ID}", algorithm="HmacSHA256", '
            f'headers="{key_headers}", signature="{signature}"'
        )
    }
    return updated_headers

def call(method: str, path: str, body: dict):
    body_bytes = get_body_bytes(body)
    body_hash = get_sha256_b64(body_bytes)
    target = f"{method.lower()} {path}"
    headers_request = headers(body_hash, target)
    url = BASE_URL + path
    print(f"Headers:\n {headers_request} \n\nUrl: \n{url} \n\nMethod: \n {method.upper()} \n\nBody: \n {body}\n\n")
    response = requests.request(method.upper(), url, headers=headers_request, data=body_bytes, timeout=30)
    try:
        data = response.json()
    except Exception:
        data = {"raw": response.text}    
    return response.status_code, data, dict(response.headers)   
