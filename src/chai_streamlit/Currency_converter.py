import streamlit as st
import requests


st.title("Live Currency Converter")
amount=st.number_input("Enter the Amount in INR",min_value=1)
target_currency = st.selectbox(
    "Convert to:",
    ["USD", "EUR", "GBP", "JPY"]
)


if st.button("Convert"):
    url="https://v6.exchangerate-api.com/v6/7469b11d4f7090a87bc6fcfa/latest/USD"
    response=requests.get(url)


    if response.status_code==200:
        data=response.json()
        rate=data["conversion_rates"][target_currency]
        converted=rate*amount
        st.success(f"{amount} INR={converted} {target_currency}")
    else:
        st.error("Falied to fetch conversion")