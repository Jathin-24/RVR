# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

---

## Authentication Endpoints

### Register User
**POST** `/api/auth/register`

Register a new user. The first user automatically becomes `super_admin`.

**Request Body:**
```json
{
  "email": "user@rvr.edu",
  "password": "password123",
  "name": "John Doe"
}
```

**Response:** `201 Created`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@rvr.edu",
    "name": "John Doe",
    "role": "super_admin"
  }
}
```

**Errors:**
- `400`: Email already registered

---

### Login
**POST** `/api/auth/login`

Login with email and password.

**Request Body:**
```json
{
  "email": "user@rvr.edu",
  "password": "password123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@rvr.edu",
    "name": "John Doe",
    "role": "super_admin"
  }
}
```

**Errors:**
- `401`: Invalid email or password

---

### Get Current User
**GET** `/api/auth/me`

Get information about the currently authenticated user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "email": "user@rvr.edu",
  "name": "John Doe",
  "role": "super_admin",
  "created_at": "2024-01-15T10:30:00"
}
```

**Errors:**
- `401`: Unauthorized (invalid or missing token)

---

### List All Users
**GET** `/api/auth/users`

List all registered users. **Requires super_admin role.**

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "email": "admin@rvr.edu",
    "name": "Admin User",
    "role": "super_admin",
    "created_at": "2024-01-15T10:30:00"
  },
  {
    "id": 2,
    "email": "user@rvr.edu",
    "name": "Regular User",
    "role": "user",
    "created_at": "2024-01-15T11:00:00"
  }
]
```

**Errors:**
- `401`: Unauthorized
- `403`: Forbidden (not super_admin)

---

### Update User Role
**PUT** `/api/auth/users/{user_id}/role`

Update a user's role. **Requires super_admin role.**

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "role": "admin"
}
```

**Valid roles:** `user`, `admin`, `super_admin`

**Response:** `200 OK`
```json
{
  "id": 2,
  "email": "user@rvr.edu",
  "name": "Regular User",
  "role": "admin",
  "created_at": "2024-01-15T11:00:00"
}
```

**Errors:**
- `400`: Invalid role or attempting to change own role
- `401`: Unauthorized
- `403`: Forbidden (not super_admin)
- `404`: User not found

---

## Document Endpoints

### Upload Document
**POST** `/api/documents/upload`

Upload and process a document. **Requires admin or super_admin role.**

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request Body:**
- `file`: Document file (TXT, PDF, or DOCX, max 10MB)

**Response:** `201 Created`
```json
{
  "id": 1,
  "filename": "20240115_103000_circular.pdf",
  "original_name": "circular.pdf",
  "file_type": "pdf",
  "file_size": 524288,
  "chunk_count": 15,
  "uploaded_at": "2024-01-15T10:30:00",
  "uploader_name": "Admin User",
  "uploader_email": "admin@rvr.edu"
}
```

**Errors:**
- `400`: Invalid file type, file too large, or no text extracted
- `401`: Unauthorized
- `403`: Forbidden (not admin/super_admin)
- `500`: Processing error

---

### List Documents
**GET** `/api/documents`

List all uploaded documents. **Accessible to all authenticated users.**

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "filename": "20240115_103000_circular.pdf",
    "original_name": "circular.pdf",
    "file_type": "pdf",
    "file_size": 524288,
    "chunk_count": 15,
    "uploaded_at": "2024-01-15T10:30:00",
    "uploader_name": "Admin User",
    "uploader_email": "admin@rvr.edu"
  }
]
```

**Errors:**
- `401`: Unauthorized

---

### Delete Document
**DELETE** `/api/documents/{document_id}`

Delete a document. **Requires admin or super_admin role.**

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `204 No Content`

**Errors:**
- `401`: Unauthorized
- `403`: Forbidden (not admin/super_admin)
- `404`: Document not found

---

## Chat Endpoints

### Process Query
**POST** `/api/chat/query`

Ask a question and get an AI-generated answer based on uploaded documents. **Accessible to all authenticated users.**

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "query": "What are the upcoming events in January?"
}
```

**Response:** `200 OK`
```json
{
  "answer": "Based on the uploaded circulars, the upcoming events in January include:\n1. Annual Day on January 20th\n2. Technical Symposium on January 25-26th\n3. Sports Meet on January 30th",
  "sources": [
    {
      "document_id": 1,
      "original_name": "january_events.pdf",
      "chunk_index": 2,
      "relevance_score": 0.92
    },
    {
      "document_id": 3,
      "original_name": "annual_calendar.pdf",
      "chunk_index": 5,
      "relevance_score": 0.87
    }
  ],
  "query": "What are the upcoming events in January?"
}
```

**Errors:**
- `400`: Empty query
- `401`: Unauthorized
- `500`: Processing error

---

## Error Response Format

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common HTTP Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `204 No Content`: Request successful, no content to return
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Missing or invalid authentication
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

---

## Rate Limiting

Currently, there are no rate limits implemented. In production, consider implementing rate limiting for:
- Authentication endpoints (prevent brute force)
- Document upload (prevent abuse)
- Query endpoint (manage API costs)

---

## Webhooks

Not currently implemented. Future versions may include webhooks for:
- Document processing completion
- New document uploads
- User role changes
