import os, sys
import streamlit as st
import pandas as pd
import pydeck as pdk   # <-- for advanced map visualization

# Ensure project root is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Entities.Customer import Customer
from Entities.Address import Address
from Entities.Country import Country
from Entities.Payment import Payment

from Services.CustomerService import CustomerService
from Services.AddressService import AddressService
from Services.CountryService import CountryService
from Services.PaymentService import PaymentService
from Services.GeoService import GeoService   # <-- new helper

# ---------------- Page Config ----------------
st.set_page_config(page_title="Customer Inventory App", layout="wide")

# ---------------- Tabs ----------------
tabs = ["👤 Customers", "🏠 Addresses", "🌍 Countries", "💳 Payments"]
active_tab = st.sidebar.radio("📂 Select Entity", tabs)

# Sidebar controls change depending on active tab
st.sidebar.markdown("---")
row_limit = st.sidebar.slider("Rows to display", min_value=5, max_value=50, value=10)

search_term = None
if active_tab == "👤 Customers":
    search_term = st.sidebar.text_input("🔍 Search Customer by Name")
elif active_tab == "🏠 Addresses":
    search_term = st.sidebar.text_input("🔍 Search Address by City/Street")
elif active_tab == "🌍 Countries":
    search_term = st.sidebar.text_input("🔍 Search Country by Name")
elif active_tab == "💳 Payments":
    search_term = st.sidebar.text_input("🔍 Search Payment by Mode")

st.sidebar.markdown("---")
st.sidebar.info("Use the sidebar to filter and the main area to manage CRUD operations.")

# ---------------- Customers ----------------
if active_tab == "👤 Customers":
    st.header("Manage Customers")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("➕ Add New Customer")
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0)
        city = st.text_input("City")
        salary = st.number_input("Salary", min_value=0.0)
        address_id = st.number_input("Address ID", min_value=0)
        country_id = st.number_input("Country ID", min_value=0)

        if st.button("Create Customer"):
            cust = Customer(None, name, age, city, salary, address_id, country_id)
            CustomerService.create_customer(cust)
            st.success(f"Customer {name} created successfully!")

    with col2:
        st.subheader("📋 Customer List")
        customers = CustomerService.list_customers(limit=row_limit)
        if search_term:
            customers = [c for c in customers if search_term.lower() in c.CustName.lower()]
        if customers:
            st.dataframe([c.__dict__ for c in customers])
        else:
            st.warning("No customers found.")

    with st.expander("🔍 Find Customer by ID"):
        cust_id = st.number_input("Customer ID", min_value=0, key="cust_id")
        if st.button("Get Customer"):
            customer = CustomerService.get_customer(cust_id)
            if customer:
                st.json(customer.__dict__)
            else:
                st.error("Customer not found")

    with st.expander("🗑️ Delete Customer"):
        delete_id = st.number_input("Delete Customer ID", min_value=0, key="delete_cust")
        if st.button("Delete Customer"):
            result = CustomerService.delete_customer(delete_id)
            if result:
                st.success(f"Customer {delete_id} deleted")
            else:
                st.error("Customer not found")

    # --- Map Visualization ---
    st.subheader("🗺️ Customer Locations")
    if customers:
        df_map = GeoService.get_customer_locations(customers)
        if not df_map.empty:
            # Define a Pydeck layer
            layer = pdk.Layer(
                "ScatterplotLayer",
                data=df_map,
                get_position='[lon, lat]',
                get_color='[200, 30, 0, 160]',
                get_radius=50000,
                pickable=True
            )

            # Define the view state (centered on average location)
            view_state = pdk.ViewState(
                latitude=df_map["lat"].mean(),
                longitude=df_map["lon"].mean(),
                zoom=4,
                pitch=0
            )

            # Tooltip
            tooltip = {"text": "📍 {name}\nCity: {city}"}

            # Render the map
            st.pydeck_chart(pdk.Deck(
                layers=[layer],
                initial_view_state=view_state,
                tooltip=tooltip
            ))
        else:
            st.info("No geocoded customer addresses available yet.")

# ---------------- Addresses ----------------
elif active_tab == "🏠 Addresses":
    st.header("Manage Addresses")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("➕ Add New Address")
        street = st.text_input("Street")
        city = st.text_input("City", key="addr_city")
        state = st.text_input("State")
        zipcode = st.text_input("Zip Code")
        country_id = st.number_input("Country ID (for address)", min_value=0)

        if st.button("Create Address"):
            addr = Address(None, street, city, state, zipcode, country_id)
            AddressService.create_address(addr)
            st.success("Address created successfully!")

    with col2:
        st.subheader("📋 Address List")
        addresses = AddressService.list_addresses(limit=row_limit)
        if search_term:
            addresses = [a for a in addresses if search_term.lower() in (a.street.lower() + a.city.lower())]
        if addresses:
            st.dataframe([a.__dict__ for a in addresses])
        else:
            st.warning("No addresses found.")

# ---------------- Countries ----------------
elif active_tab == "🌍 Countries":
    st.header("Manage Countries")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("➕ Add New Country")
        cname = st.text_input("Country Name")

        if st.button("Create Country"):
            country = Country(None, cname)
            CountryService.create_country(country)
            st.success("Country created successfully!")

    with col2:
        st.subheader("📋 Country List")
        countries = CountryService.list_countries(limit=row_limit)
        if search_term:
            countries = [c for c in countries if search_term.lower() in c.country_name.lower()]
        if countries:
            st.dataframe([c.__dict__ for c in countries])
        else:
            st.warning("No countries found.")

# ---------------- Payments ----------------
elif active_tab == "💳 Payments":
    st.header("Manage Payments")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("➕ Add New Payment")
        cust_id = st.number_input("Customer ID (for payment)", min_value=0, key="pay_cust")
        amount = st.number_input("Amount", min_value=0.0)
        mode = st.text_input("Payment Method")
        address_id = st.number_input("Address ID (for payment)", min_value=0)
        country_id = st.number_input("Country ID (for payment)", min_value=0)

        if st.button("Create Payment"):
            payment = Payment(None, cust_id, amount, mode, None, address_id, country_id)
            PaymentService.create_payment(payment)
            st.success("Payment created successfully!")

    with col2:
        st.subheader("📋 Payment List")
        payments = PaymentService.list_payments(limit=row_limit)
        if search_term:
            payments = [p for p in payments if search_term.lower() in p.mode.lower()]
        if payments:
            st.dataframe([p.__dict__ for p in payments])
        else:
            st.warning("No payments found.")
