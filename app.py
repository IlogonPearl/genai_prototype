import streamlit as st
import pandas as pd

# Simple menu
menu = pd.DataFrame({
    "Item": ["Burger", "Fries", "Soda", "Sandwich"],
    "Price": [50, 30, 20, 40]
})

st.title("🍽️ School Canteen Ordering System")

st.subheader("📋 Menu")
st.table(menu)

# Select order
order = st.multiselect("Select your items", menu["Item"])
if order:
    total = sum(menu[menu["Item"].isin(order)]["Price"])
    st.write("🛒 Your order:", order)
    st.write("💰 Total: ₱", total)

    if st.button("Confirm Order"):
        st.success("✅ Order placed! Please wait for your queue number.")
