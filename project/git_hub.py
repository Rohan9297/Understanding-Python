from datetime import datetime
import requests

BASE_URL = "https://api.carbonintensity.org.uk/intensity"


def fetch_last_half_hour() -> int:
    """
    Fetch the actual CO2 intensity for the last half hour.
    Returns:
        int: The actual CO2 intensity (gCO2/kWh).
    """
    try:
        response = requests.get(BASE_URL, timeout=10)
        response.raise_for_status()
        data = response.json().get("data", [])
        if not data:
            raise ValueError("No data found in API response.")
        return data[0]["intensity"]["actual"]
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching data: {e}")
    except (KeyError, ValueError) as e:
        raise RuntimeError(f"Unexpected API response structure: {e}")


def fetch_from_to(start: datetime, end: datetime) -> list[dict]:
    """
    Fetch CO2 intensity data for a specific date range.
    Args:
        start (datetime): The start date and time.
        end (datetime): The end date and time.
    Returns:
        list[dict]: A list of intensity data for the specified range.
    """
    start_str = start.strftime("%Y-%m-%dT%H:%MZ")
    end_str = end.strftime("%Y-%m-%dT%H:%MZ")
    url = f"{BASE_URL}/{start_str}/{end_str}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json().get("data", [])
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching data: {e}")


if __name__ == "__main__":
    # Example usage
    try:
        # Fetch emissions for the last half hour
        last_half_hour_intensity = fetch_last_half_hour()
        print(f"CO2 intensity in the last half hour: {last_half_hour_intensity} gCO2/kWh")

        # Fetch emissions for a specific date range
        start_date = datetime(2020, 10, 1, 0, 0)
        end_date = datetime(2020, 10, 3, 23, 59)
        emissions = fetch_from_to(start=start_date, end=end_date)
        for entry in emissions:
            print(
                f"From {entry['from']} to {entry['to']}: "
                f"{entry['intensity']['actual']} gCO2/kWh"
            )
    except RuntimeError as e:
        print(e)
