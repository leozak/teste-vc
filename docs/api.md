# API Documentation

## POST /api/extract

**Request**:
```json
{
  "url": "https://example.com"
}
```

**Responses**:
- **200 OK**: `{ "content": "extracted text ..." }`
- **400 Bad Request**: JSON:API error format:
  ```json
  {
    "errors": [
      { "code": "invalid_url", "detail": "Invalid URL supplied" }
    ]
  }
  ```
- **502 Bad Gateway**: JSON:API error format:
  ```json
  {
    "errors": [
      { "code": "fetch_failed", "detail": "Failed to fetch or parse the URL" }
    ]
  }
  ```