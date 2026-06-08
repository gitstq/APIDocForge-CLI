"""
Sample API with APIDocForge-compatible documentation comments
This file demonstrates the supported comment formats
"""

from typing import List, Dict, Optional


def get_users():
    """
    @api GET /users
    Get all users
    @description Retrieve a paginated list of all registered users in the system.
    Supports filtering by role, status, and search query.
    @param {string} [optional] search Search query for username or email
    @param {string} [optional] role Filter by user role (admin, user, guest)
    @param {string} [optional] status Filter by account status (active, inactive, suspended)
    @param {integer} [optional] page Page number for pagination (default: 1)
    @param {integer} [optional] limit Number of items per page (default: 20, max: 100)
    @response 200 {array} List of user objects with pagination metadata
    @response 400 {object} Invalid query parameters
    @response 401 {object} Authentication required
    @response 429 {object} Rate limit exceeded
    @tags User
    @auth
    """
    pass


def get_user_by_id():
    """
    @api GET /users/{id}
    Get user by ID
    @description Retrieve detailed information about a specific user by their unique identifier.
    Includes profile data, permissions, and account metadata.
    @param {string} id User unique identifier (UUID format)
    @response 200 {object} User details object
    @response 404 {object} User not found
    @response 401 {object} Authentication required
    @tags User
    @auth
    """
    pass


def create_user():
    """
    @api POST /users
    Create a new user
    @description Register a new user account with email verification.
    Sends a confirmation email upon successful creation.
    @param {string} username Unique username (3-30 characters, alphanumeric)
    @param {string} email Valid email address
    @param {string} password Secure password (min 8 characters, must include uppercase, number, symbol)
    @param {string} [optional] full_name User's full name
    @param {string} [optional] role Initial role assignment (default: user)
    @response 201 {object} Created user object with verification token
    @response 400 {object} Validation error - invalid input data
    @response 409 {object} Username or email already exists
    @response 422 {object} Password does not meet security requirements
    @tags User
    """
    pass


def update_user():
    """
    @api PUT /users/{id}
    Update user information
    @description Fully update a user's profile information.
    Replaces all fields with the provided data.
    @param {string} id User unique identifier
    @param {string} [optional] email Updated email address
    @param {string} [optional] full_name Updated full name
    @param {string} [optional] avatar_url Profile picture URL
    @param {object} [optional] preferences User preference settings
    @response 200 {object} Updated user object
    @response 400 {object} Invalid input data
    @response 404 {object} User not found
    @response 401 {object} Authentication required
    @response 403 {object} Insufficient permissions
    @tags User
    @auth
    """
    pass


def delete_user():
    """
    @api DELETE /users/{id}
    Delete user account
    @description Permanently delete a user account and all associated data.
    This action is irreversible. Consider deactivation for temporary removal.
    @param {string} id User unique identifier
    @param {boolean} [optional] permanent Force permanent deletion bypassing soft-delete
    @response 204 No content - Successfully deleted
    @response 404 {object} User not found
    @response 401 {object} Authentication required
    @response 403 {object} Cannot delete admin users
    @tags User
    @auth
    """
    pass


def get_posts():
    """
    @api GET /posts
    Get all posts
    @description Retrieve a list of blog posts with support for filtering,
    sorting, and full-text search.
    @param {string} [optional] category Filter by post category
    @param {string} [optional] author Filter by author username
    @param {string} [optional] tag Filter by tag name
    @param {string} [optional] sort Sort order (newest, oldest, popular)
    @param {integer} [optional] page Page number
    @param {integer} [optional] limit Items per page
    @response 200 {array} List of post objects
    @response 400 {object} Invalid filter parameters
    @tags Content
    """
    pass


def create_post():
    """
    @api POST /posts
    Create a new blog post
    @description Publish a new blog post with markdown content support.
    Automatically generates slug and excerpt if not provided.
    @param {string} title Post title (5-200 characters)
    @param {string} content Post content in markdown format
    @param {string} [optional] slug URL-friendly identifier (auto-generated from title)
    @param {string} [optional] excerpt Short description (auto-generated from content)
    @param {array} [optional] tags List of tag names
    @param {string} [optional] category Post category
    @param {boolean} [optional] published Publish immediately (default: false, creates draft)
    @response 201 {object} Created post object
    @response 400 {object} Content validation failed
    @response 401 {object} Authentication required
    @response 413 {object} Content exceeds maximum size limit
    @tags Content
    @auth
    """
    pass


def get_analytics_dashboard():
    """
    @api GET /analytics/dashboard
    Get analytics dashboard data
    @description Retrieve aggregated analytics data for the dashboard view.
    Includes traffic metrics, user engagement, and content performance.
    @param {string} [optional] period Time period (today, week, month, year)
    @param {string} [optional] metric Specific metric to retrieve (views, clicks, conversions)
    @response 200 {object} Dashboard analytics data
    @response 401 {object} Authentication required
    @response 403 {object} Admin access required
    @tags Analytics
    @auth
    """
    pass


def send_notification():
    """
    @api POST /notifications/send
    Send push notification
    @description Send push notifications to specified users or user segments.
    Supports title, body, custom data payload, and deep linking.
    @param {string} title Notification title (max 50 characters)
    @param {string} body Notification body text (max 200 characters)
    @param {array} [optional] user_ids Target specific users by ID
    @param {string} [optional] segment Target user segment (all, premium, active)
    @param {object} [optional] data Custom payload data
    @param {string} [optional] deep_link App deep link URL
    @response 202 {object} Notification queued for delivery
    @response 400 {object} Invalid notification payload
    @response 401 {object} Authentication required
    @response 403 {object} Notification permissions required
    @tags Notification
    @auth
    """
    pass


def search_content():
    """
    @api GET /search
    Search across all content
    @description Full-text search across posts, users, and comments.
    Supports advanced query syntax and faceted search results.
    @param {string} q Search query string (min 2 characters)
    @param {string} [optional] type Content type filter (post, user, comment, all)
    @param {string} [optional] sort Result sorting (relevance, date, popularity)
    @param {integer} [optional] page Page number
    @param {integer} [optional] limit Results per page (default: 20)
    @response 200 {object} Search results with highlights and facets
    @response 400 {object} Query too short or invalid
    @response 422 {object} Search service temporarily unavailable
    @tags Search
    """
    pass


def deprecated_endpoint():
    """
    @api GET /v1/legacy/data
    Get legacy data (Deprecated)
    @description This endpoint is deprecated. Use GET /v2/data instead.
    Will be removed in API version 2.0 (scheduled: 2026-01-01).
    @response 200 {object} Legacy data format
    @response 410 {object} Endpoint permanently removed
    @deprecated
    @tags Admin
    @auth
    """
    pass
