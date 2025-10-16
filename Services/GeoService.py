import requests
import pandas as pd
from Services.AddressService import AddressService
from Services.CountryService import CountryService

class GeoService:

    @staticmethod
    def geocode_address(street, city, state, zip_code, country_name):
        """Convert address to lat/lon using OpenStreetMap Nominatim API."""
        query = f"{street}, {city}, {state}, {zip_code}, {country_name}"
        url = "https://nominatim.openstreetmap.org/search"
        params = {"q": query, "format": "json"}
        response = requests.get(url, params=params, headers={"User-Agent": "streamlit-app"})
        if response.ok and response.json():
            data = response.json()[0]
            return float(data["lat"]), float(data["lon"])
        return None, None

    @staticmethod
    def get_customer_locations(customers):
        """Return DataFrame of customer locations with lat/lon for mapping."""
        points = []
        for c in customers:
            addr = AddressService.get_address(c.address_id) if c.address_id else None
            country = CountryService.get_country(c.country_id) if c.country_id else None
            if addr and country:
                lat, lon = GeoService.geocode_address(
                    addr.street, addr.city, addr.state, addr.zip, country.country_name
                )
                if lat and lon:
                    points.append({
                        "lat": lat,
                        "lon": lon,
                        "name": c.CustName,
                        "city": addr.city
                    })
        return pd.DataFrame(points)
