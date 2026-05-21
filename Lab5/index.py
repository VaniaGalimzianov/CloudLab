import json
import re
from datetime import datetime

LOGIN = "galimzianov_ivan"


def get_path(event):
    return (event.get("url") or event.get("rawPath") or event.get("path") or "/").split("?", 1)[0] or "/"


def handler(event, context):
    path = get_path(event)
    today = datetime.now().strftime("%d%m%y")

    if path == f"/{today}/" or path == f"/{today}":
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "date": datetime.now().strftime("%d-%m-%Y"),
                "login": LOGIN
            }, ensure_ascii=False),
            "isBase64Encoded": False
        }

    m = re.fullmatch(r"/api/rv/([a-z]+)/?", path)
    if m:
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "text/plain; charset=utf-8"
            },
            "body": m.group(1)[::-1],
            "isBase64Encoded": False
        }

    return {
        "statusCode": 404,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "error": f"Not Found: {path}"
        }, ensure_ascii=False),
        "isBase64Encoded": False
    }