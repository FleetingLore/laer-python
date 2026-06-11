
import urllib3

# Creating a PoolManager instance for sending requests.
http = urllib3.PoolManager()

# Sending a GET request and getting back response as HTTPResponse object.
resp = http.request("GET", "https://httpbin.org/robots.txt")

# Print the returned data.
print(resp.data)
# b"User-agent: *\nDisallow: /deny\n"

print("\n\nPoolManager\n")

# Create an instance of the urllib3.PoolManager
http = urllib3.PoolManager()

# Specify the URL you want to make a GET request to
url = 'https://www.example.com'

# Send a GET request
response = http.request('GET', url)

# Print the response status code and the response content
print(f'Status Code: {response.status}')
print('Response Content:')
print(response.data.decode('utf-8'))
