
import urllib3
from bs4 import BeautifulSoup

# Create a connection pool manager
http = urllib3.PoolManager()

# Step 1: Send an initial GET request
initial_url = "https://www.example.com"
response1 = http.request("GET", initial_url)

try:
    if response1.status == 200:
        # Step 2: Parse HTML content to find a link
        soup = BeautifulSoup(response1.data, "html.parser")
        print(soup)

        for a in soup.find_all('a', href=True):
            print("link: " +str(a))
            # Extract the link
            # Step 3: Send a second GET request to the extracted link
            response2 = http.request("GET", a['href'])

            if response2.status == 200:
                # Handle the content of the target page here
                print("Target page content:")
                print(response2.data.decode("utf-8"))
            else:
                print(f"HTTP request to target page failed with status code: {response2.status}")
        else:
            print("Link not found in HTML content.")
    else:
        print(f"HTTP request to initial page failed with status code: {response1.status}")
except Exception as e:
    print(f"Error: {e}")
finally:
    # Release connections
    response1.release_conn()
    if "response2" in locals():
        response2.release_conn()
