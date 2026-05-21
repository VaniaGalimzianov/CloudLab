import json
import base64

LOGIN = "galimzianov_ivan"


def get_path(event):
    return (event.get("url") or event.get("path") or "/").split("?", 1)[0]


def get_headers(event):
    headers = event.get("headers")
    if isinstance(headers, dict):
        return {k.lower(): v for k, v in headers.items()}
    return {}


def get_body(event):
    body = event.get("body", "")

    if body is None:
        return ""

    if event.get("isBase64Encoded") is True:
        try:
            body = base64.b64decode(body).decode("utf-8")
        except Exception:
            body = ""

    return str(body)


def handler(event, context):

    path = get_path(event)

    if path.rstrip("/") == "/result4":

        headers = get_headers(event)

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS",
                "Access-Control-Allow-Headers": "x-test,ngrok-skip-browser-warning,Content-Type,Accept,Access-Control-Allow-Headers"
            },
            "body": json.dumps({
                "message": LOGIN,
                "x-result": headers.get("x-test", ""),
                "x-body": get_body(event)
            }),
            "isBase64Encoded": False
        }

    return {
        "statusCode": 404,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "error": f"Not Found: {path}"
        })
    }