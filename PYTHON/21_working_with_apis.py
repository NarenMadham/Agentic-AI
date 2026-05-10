"""
CONCEPT 21: WORKING WITH APIs
==============================

APIs (Application Programming Interfaces) allow programs to communicate.
Python's requests library makes working with web APIs simple.

KEY POINTS TO REMEMBER:
-----------------------
1. APIs enable communication between applications
2. REST APIs use HTTP methods (GET, POST, PUT, DELETE)
3. requests library for HTTP requests
4. JSON is common data format for APIs
5. Handle authentication (API keys, tokens)
6. Check status codes (200 = success, 404 = not found)
7. Handle errors and timeouts
8. Rate limiting prevents too many requests
"""

# ============================================================================
# SECTION 1: MAKING HTTP REQUESTS
# ============================================================================
print("="*60)
print("MAKING HTTP REQUESTS")
print("="*60)

# Note: requests library needed (pip install requests)
# For demonstration, we'll show the concepts

print("HTTP Methods:")
print("  GET    - Retrieve data")
print("  POST   - Create data")
print("  PUT    - Update data")
print("  DELETE - Remove data")
print("  PATCH  - Partial update")

# Example GET request (conceptual)
print("\nGET Request Example:")
print("""
import requests

response = requests.get('https://api.example.com/users')
print(f"Status: {response.status_code}")
print(f"Data: {response.json()}")
""")

# Example POST request
print("\nPOST Request Example:")
print("""
data = {'name': 'Alice', 'email': 'alice@example.com'}
response = requests.post('https://api.example.com/users', json=data)
print(f"Created: {response.json()}")
""")

# ============================================================================
# SECTION 2: WORKING WITH JSON
# ============================================================================
print("\n" + "="*60)
print("WORKING WITH JSON")
print("="*60)

import json

# Python to JSON
data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "JavaScript"],
    "active": True
}

json_string = json.dumps(data, indent=2)
print(f"Python to JSON:")
print(json_string)

# JSON to Python
json_data = '{"name": "Bob", "age": 30}'
python_data = json.loads(json_data)
print(f"\nJSON to Python:")
print(f"Name: {python_data['name']}")
print(f"Age: {python_data['age']}")

# ============================================================================
# SECTION 3: STATUS CODES
# ============================================================================
print("\n" + "="*60)
print("HTTP STATUS CODES")
print("="*60)

status_codes = {
    200: "OK - Request successful",
    201: "Created - Resource created",
    204: "No Content - Successful, no data returned",
    400: "Bad Request - Invalid request",
    401: "Unauthorized - Authentication required",
    403: "Forbidden - No permission",
    404: "Not Found - Resource doesn't exist",
    500: "Internal Server Error - Server error",
    503: "Service Unavailable - Server down"
}

print("Common HTTP Status Codes:")
for code, description in status_codes.items():
    print(f"  {code}: {description}")

# ============================================================================
# SECTION 4: QUERY PARAMETERS
# ============================================================================
print("\n" + "="*60)
print("QUERY PARAMETERS")
print("="*60)

print("Query parameters filter or modify requests:")
print("\nExample URLs:")
print("  https://api.example.com/users?page=2&limit=10")
print("  https://api.example.com/search?q=python&sort=date")

print("\nPython code:")
print("""
params = {
    'page': 2,
    'limit': 10,
    'sort': 'name'
}
response = requests.get('https://api.example.com/users', params=params)
""")

# ============================================================================
# SECTION 5: HEADERS AND AUTHENTICATION
# ============================================================================
print("\n" + "="*60)
print("HEADERS AND AUTHENTICATION")
print("="*60)

print("Common headers:")
print("  Content-Type: application/json")
print("  Authorization: Bearer <token>")
print("  User-Agent: MyApp/1.0")

print("\nAuthentication examples:")
print("""
# API Key
headers = {'X-API-Key': 'your-api-key'}
response = requests.get(url, headers=headers)

# Bearer Token
headers = {'Authorization': 'Bearer your-token'}
response = requests.get(url, headers=headers)

# Basic Auth
from requests.auth import HTTPBasicAuth
response = requests.get(url, auth=HTTPBasicAuth('user', 'pass'))
""")

# ============================================================================
# SECTION 6: ERROR HANDLING
# ============================================================================
print("\n" + "="*60)
print("ERROR HANDLING")
print("="*60)

print("Proper error handling:")
print("""
try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()  # Raises exception for 4xx/5xx
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection failed")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
""")

# ============================================================================
# SECTION 7: PRACTICAL API WRAPPER
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL API WRAPPER")
print("="*60)

class APIClient:
    """Simple API client wrapper"""
    
    def __init__(self, base_url, api_key=None):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = None  # Would be requests.Session()
    
    def _get_headers(self):
        """Get request headers"""
        headers = {'Content-Type': 'application/json'}
        if self.api_key:
            headers['X-API-Key'] = self.api_key
        return headers
    
    def get(self, endpoint, params=None):
        """GET request"""
        url = f"{self.base_url}/{endpoint}"
        print(f"GET {url}")
        # return self.session.get(url, headers=self._get_headers(), params=params)
        return {"status": "success", "data": "example data"}
    
    def post(self, endpoint, data):
        """POST request"""
        url = f"{self.base_url}/{endpoint}"
        print(f"POST {url}")
        # return self.session.post(url, headers=self._get_headers(), json=data)
        return {"status": "created", "data": data}
    
    def put(self, endpoint, data):
        """PUT request"""
        url = f"{self.base_url}/{endpoint}"
        print(f"PUT {url}")
        return {"status": "updated"}
    
    def delete(self, endpoint):
        """DELETE request"""
        url = f"{self.base_url}/{endpoint}"
        print(f"DELETE {url}")
        return {"status": "deleted"}

# Usage example
client = APIClient("https://api.example.com", api_key="secret-key")
result = client.get("users", params={"page": 1})
print(f"Result: {result}")

# ============================================================================
# SECTION 8: RATE LIMITING
# ============================================================================
print("\n" + "="*60)
print("RATE LIMITING")
print("="*60)

import time

class RateLimitedAPI:
    """API client with rate limiting"""
    
    def __init__(self, calls_per_minute=60):
        self.calls_per_minute = calls_per_minute
        self.min_interval = 60.0 / calls_per_minute
        self.last_call = 0
    
    def _wait_if_needed(self):
        """Wait if needed to respect rate limit"""
        elapsed = time.time() - self.last_call
        if elapsed < self.min_interval:
            wait_time = self.min_interval - elapsed
            print(f"Rate limit: waiting {wait_time:.2f}s")
            time.sleep(wait_time)
        self.last_call = time.time()
    
    def make_request(self, endpoint):
        """Make rate-limited request"""
        self._wait_if_needed()
        print(f"Making request to {endpoint}")
        return {"status": "success"}

# Example
api = RateLimitedAPI(calls_per_minute=120)
for i in range(3):
    api.make_request(f"/endpoint{i}")

# ============================================================================
# SECTION 9: PAGINATION
# ============================================================================
print("\n" + "="*60)
print("HANDLING PAGINATION")
print("="*60)

def get_all_pages(base_url, params=None):
    """Get all pages of results"""
    all_results = []
    page = 1
    
    while True:
        print(f"Fetching page {page}...")
        # In real code:
        # response = requests.get(base_url, params={**params, 'page': page})
        # data = response.json()
        
        # Simulated response
        data = {
            "results": [f"item{i}" for i in range(5)],
            "next": page < 3  # Simulate 3 pages
        }
        
        all_results.extend(data['results'])
        
        if not data.get('next'):
            break
        
        page += 1
    
    return all_results

results = get_all_pages("https://api.example.com/items")
print(f"Total results: {len(results)}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Weather API wrapper
class WeatherAPI:
    """Weather API client"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.weather.com"
    
    def get_current_weather(self, city):
        """Get current weather for city"""
        print(f"Getting weather for {city}")
        # In real code: requests.get(...)
        return {
            "city": city,
            "temperature": 72,
            "condition": "Sunny",
            "humidity": 45
        }
    
    def get_forecast(self, city, days=5):
        """Get weather forecast"""
        print(f"Getting {days}-day forecast for {city}")
        return [
            {"day": f"Day {i+1}", "temp": 70 + i}
            for i in range(days)
        ]

weather = WeatherAPI("api-key")
current = weather.get_current_weather("New York")
print(f"Current weather: {current}")

# Example 2: Data fetcher with retry
def fetch_with_retry(url, max_retries=3):
    """Fetch data with retry logic"""
    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt + 1} of {max_retries}")
            # In real code: response = requests.get(url)
            # return response.json()
            return {"status": "success", "data": "example"}
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            wait_time = 2 ** attempt  # Exponential backoff
            print(f"Error: {e}. Retrying in {wait_time}s...")
            time.sleep(wait_time)

result = fetch_with_retry("https://api.example.com/data")
print(f"Result: {result}")

# Example 3: Caching API responses
class CachedAPI:
    """API client with caching"""
    
    def __init__(self):
        self.cache = {}
        self.cache_duration = 300  # 5 minutes
    
    def get(self, endpoint):
        """Get data with caching"""
        if endpoint in self.cache:
            cached_time, data = self.cache[endpoint]
            if time.time() - cached_time < self.cache_duration:
                print(f"Cache hit for {endpoint}")
                return data
        
        print(f"Fetching {endpoint} from API")
        # In real code: data = requests.get(...).json()
        data = {"endpoint": endpoint, "data": "fresh data"}
        
        self.cache[endpoint] = (time.time(), data)
        return data

cached_api = CachedAPI()
data1 = cached_api.get("/users")
data2 = cached_api.get("/users")  # From cache

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Use requests library for HTTP requests")
print("2. GET, POST, PUT, DELETE for different operations")
print("3. Check response.status_code for success/errors")
print("4. Use response.json() to parse JSON")
print("5. Handle timeouts and errors properly")
print("6. Implement rate limiting for API limits")
print("7. Use authentication (API keys, tokens)")
print("8. Cache responses when appropriate")
print("="*60)
