import requests
import ipinfo

def get_current_location( ):
    """Fetches approximate location based on public IP address."""
    try:
        # Get your public IP address
        ip_response = requests.get('http://localhost:8501')
        ip_response.raise_for_status() # Raise an exception for bad status codes
        ip_data = ip_response.json()
        ip_address = ip_data.get('ip')

        if not ip_address:
            print("Could not retrieve IP address.")
            return
        print(f"Public IP Address: {ip_address}")
        # Use ipinfo to get location details
        handler = ipinfo.getHandler()
        details = handler.getDetails(ip_address)
        
        print(f"IP Address: {details.ip}")
        print(f"City: {details.city}")
        print(f"Region: {details.region}")
        print(f"Country: {details.country}")
        print(f"Coordinates: {details.loc}")
        print(f"Timezone: {details.timezone}")
        print(f"Organization: {details.org}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching IP or location data: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    get_current_location()