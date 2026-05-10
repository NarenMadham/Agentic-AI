"""
PRACTICE CHALLENGE: WORKING WITH APIs
======================================

TASK: Master API Integration

Practice making HTTP requests, handling responses, and building API clients.

Note: These exercises use conceptual examples. For real API work,
install requests: pip install requests

REQUIREMENTS:
-------------

Part 1: Basic API Requests
Simulate these operations:
- GET request to fetch users
- POST request to create user
- PUT request to update user
- DELETE request to remove user
- Handle response status codes

Part 2: Query Parameters
Build URLs with query parameters:
- Pagination (page, limit)
- Filtering (status, category)
- Sorting (sort_by, order)
- Searching (q, query)
Create function build_url(base, params)

Part 3: Response Handling
Process API responses:
- Extract JSON data
- Handle different status codes
- Parse nested JSON
- Extract specific fields
- Format output

Part 4: Error Handling
Handle these scenarios:
- Connection timeout
- Server errors (500)
- Not found (404)
- Unauthorized (401)
- Rate limit exceeded (429)
Create robust error handler

Part 5: Authentication
Implement auth methods:
- API key in header
- Bearer token
- Basic auth
- OAuth simulation
Create generic auth handler

Part 6: Rate Limiting
Implement rate limiter:
- Limit calls per minute
- Track request timestamps
- Wait between requests
- Handle rate limit errors
- Show remaining quota

Part 7: Pagination
Handle paginated responses:
- Fetch all pages
- Track progress
- Handle page-based pagination
- Handle cursor-based pagination
- Combine all results

Part 8: Caching
Build caching system:
- Cache GET responses
- Set TTL (time to live)
- Invalidate cache
- Cache key generation
- Memory-efficient storage

Part 9: Retry Logic
Implement retry mechanism:
- Retry on failure
- Exponential backoff
- Max retry limit
- Log retry attempts
- Different retry strategies

Part 10: API Client Class
Build complete API client:
- Initialize with base URL, auth
- CRUD operations
- Error handling
- Rate limiting
- Caching
- Logging
- Response validation

BONUS CHALLENGES:
-----------------

Bonus 1: Async API Client
Create async version using:
- Concurrent requests
- Batch operations
- Progress tracking
- Timeout handling

Bonus 2: API Mock Server
Build mock API server:
- Define endpoints
- Return sample data
- Simulate delays
- Generate errors
- Test client against it

Bonus 3: API SDK Generator
Create tool that:
- Takes API schema
- Generates client methods
- Creates documentation
- Handles types
- Validates requests

HINTS:
------
1. Use requests.get(), .post(), .put(), .delete()
2. response.status_code for HTTP status
3. response.json() for JSON data
4. Set timeout to prevent hanging
5. Use session for connection pooling
6. Implement exponential backoff for retries
"""

# YOUR CODE HERE

# Part 1: Basic API Requests
print("="*60)
print("PART 1: BASIC API REQUESTS")
print("="*60)

# Simulated API operations (no actual HTTP calls)

def simulate_get(endpoint):
    """Simulate GET request"""
    print(f"GET {endpoint}")
    return {
        "status_code": 200,
        "data": {"users": [{"id": 1, "name": "Alice"}]}
    }

def simulate_post(endpoint, data):
    """Simulate POST request"""
    print(f"POST {endpoint}")
    return {
        "status_code": 201,
        "data": {"id": 2, **data}
    }

# TODO: Test simulated requests

# Part 2: Query Parameters
print("\n" + "="*60)
print("PART 2: QUERY PARAMETERS")
print("="*60)

def build_url(base_url, **params):
    """Build URL with query parameters"""
    # TODO: Implement
    pass

# Test
# url = build_url("https://api.example.com/users", page=2, limit=10, sort="name")
# print(url)

# Part 4: Error Handling
print("\n" + "="*60)
print("PART 4: ERROR HANDLING")
print("="*60)

def handle_api_response(response):
    """Handle different response status codes"""
    # TODO: Implement
    pass

# Part 6: Rate Limiting
print("\n" + "="*60)
print("PART 6: RATE LIMITING")
print("="*60)

class RateLimiter:
    """Rate limiter for API calls"""
    
    def __init__(self, calls_per_minute):
        # TODO: Implement
        pass
    
    def can_make_request(self):
        """Check if request can be made"""
        # TODO: Implement
        pass

# Part 10: Complete API Client
print("\n" + "="*60)
print("PART 10: COMPLETE API CLIENT")
print("="*60)

class APIClient:
    """Complete API client with all features"""
    
    def __init__(self, base_url, api_key=None):
        self.base_url = base_url
        self.api_key = api_key
        # TODO: Add caching, rate limiting, etc.
    
    def get(self, endpoint, **params):
        """GET request with all features"""
        # TODO: Implement with error handling, caching, etc.
        pass
    
    def post(self, endpoint, data):
        """POST request"""
        # TODO: Implement
        pass

# Continue with remaining parts...
