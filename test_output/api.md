# Sample API

> Auto-generated API documentation.

---

## Table of Contents

- [Admin](#admin)
- [Analytics](#analytics)
- [Content](#content)
- [Notification](#notification)
- [Search](#search)
- [User](#user)

---

## Admin

### **`GET`** `/v1/legacy/data`

Get legacy data (Deprecated)

This endpoint is deprecated. Use GET /v2/data instead.
    Will be removed in API version 2.0 (scheduled: 2026-01-01).

> ⚠️ **DEPRECATED** This endpoint is deprecated and may be removed in future versions.

> 🔒 **Authentication Required**

**Responses:**

- ✅ **200** - Legacy data format
- ❌ **410** - Endpoint permanently removed

---

## Analytics

### **`GET`** `/analytics/dashboard`

Get analytics dashboard data

Retrieve aggregated analytics data for the dashboard view.
    Includes traffic metrics, user engagement, and content performance.

> 🔒 **Authentication Required**

**Responses:**

- ✅ **200** - Dashboard analytics data
- ❌ **401** - Authentication required
- ❌ **403** - Admin access required

---

## Content

### **`GET`** `/posts`

Get all posts

Retrieve a list of blog posts with support for filtering,
    sorting, and full-text search.

**Responses:**

- ✅ **200** - List of post objects
- ❌ **400** - Invalid filter parameters

---

### **`POST`** `/posts`

Create a new blog post

Publish a new blog post with markdown content support.
    Automatically generates slug and excerpt if not provided.

> 🔒 **Authentication Required**

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `title` | string | query | Yes | Post title (5-200 characters) |
| `content` | string | query | Yes | Post content in markdown format |

**Responses:**

- ✅ **201** - Created post object
- ❌ **400** - Content validation failed
- ❌ **401** - Authentication required
- ❌ **413** - Content exceeds maximum size limit

---

## Notification

### **`POST`** `/notifications/send`

Send push notification

Send push notifications to specified users or user segments.
    Supports title, body, custom data payload, and deep linking.

> 🔒 **Authentication Required**

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `title` | string | query | Yes | Notification title (max 50 characters) |
| `body` | string | query | Yes | Notification body text (max 200 characters) |

**Responses:**

- ✅ **202** - Notification queued for delivery
- ❌ **400** - Invalid notification payload
- ❌ **401** - Authentication required
- ❌ **403** - Notification permissions required

---

## Search

### **`GET`** `/search`

Search across all content

Full-text search across posts, users, and comments.
    Supports advanced query syntax and faceted search results.

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `q` | string | query | Yes | Search query string (min 2 characters) |

**Responses:**

- ✅ **200** - Search results with highlights and facets
- ❌ **400** - Query too short or invalid
- ❌ **422** - Search service temporarily unavailable

---

## User

### **`GET`** `/users`

Get all users

Retrieve a paginated list of all registered users in the system.
    Supports filtering by role, status, and search query.

> 🔒 **Authentication Required**

**Responses:**

- ✅ **200** - List of user objects with pagination metadata
- ❌ **400** - Invalid query parameters
- ❌ **401** - Authentication required
- ❌ **429** - Rate limit exceeded

---

### **`GET`** `/users/{id}`

Get user by ID

Retrieve detailed information about a specific user by their unique identifier.
    Includes profile data, permissions, and account metadata.

> 🔒 **Authentication Required**

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `id` | string | path | Yes | User unique identifier (UUID format) |

**Responses:**

- ✅ **200** - User details object
- ❌ **404** - User not found
- ❌ **401** - Authentication required

---

### **`POST`** `/users`

Create a new user

Register a new user account with email verification.
    Sends a confirmation email upon successful creation.

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `username` | string | query | Yes | Unique username (3-30 characters, alphanumeric) |
| `email` | string | query | Yes | Valid email address |
| `password` | string | query | Yes | Secure password (min 8 characters, must include uppercase, number, symbol) |

**Responses:**

- ✅ **201** - Created user object with verification token
- ❌ **400** - Validation error - invalid input data
- ❌ **409** - Username or email already exists
- ❌ **422** - Password does not meet security requirements

---

### **`PUT`** `/users/{id}`

Update user information

Fully update a user's profile information.
    Replaces all fields with the provided data.

> 🔒 **Authentication Required**

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `id` | string | path | Yes | User unique identifier |

**Responses:**

- ✅ **200** - Updated user object
- ❌ **400** - Invalid input data
- ❌ **404** - User not found
- ❌ **401** - Authentication required
- ❌ **403** - Insufficient permissions

---

### **`DELETE`** `/users/{id}`

Delete user account

Permanently delete a user account and all associated data.
    This action is irreversible. Consider deactivation for temporary removal.

> 🔒 **Authentication Required**

**Parameters:**

| Name | Type | Location | Required | Description |
|------|------|----------|----------|-------------|
| `id` | string | path | Yes | User unique identifier |

**Responses:**

- ✅ **204** - No content - Successfully deleted
- ❌ **404** - User not found
- ❌ **401** - Authentication required
- ❌ **403** - Cannot delete admin users

---
