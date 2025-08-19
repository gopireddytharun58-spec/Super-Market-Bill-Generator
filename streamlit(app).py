import streamlit as st
from datetime import datetime

# Set page config
st.set_page_config(page_title="Tharun Supermarket Billing", layout="centered")

# Title
st.title("🛒 Tharun Supermarket Billing System")

# Input for name
name = st.text_input("Enter your name:")

# Show item list
if st.checkbox("Show Items List"):
    st.markdown("""
    **Available Items:**
    - rice: Rs 20/kg  
    - sugar: Rs 30/kg  
    - salt: Rs 20/kg  
    - oil: Rs 80/kg  
    - paneer: Rs 110/kg  
    - maggie: Rs 50/kg  
    - boost: Rs 90/kg  
    - colgate: Rs 85/kg  
    """)

# Items dictionary
items = {
    "rice": 20,
    "sugar": 30,
    "salt": 20,
    "oil": 80,
    "paneer": 110,
    "maggie": 50,
    "boost": 90,
    "colgate": 85
}

# Session state for cart
if 'cart' not in st.session_state:
    st.session_state.cart = []

st.subheader("🛍️ Select Items to Add to Cart")

# Multi-select for items
selected_items = st.multiselect("Choose items:", options=list(items.keys()))

# Collect quantities for each selected item
item_quantities = {}
if selected_items:
    st.markdown("#### Enter Quantity for Selected Items:")
    for item in selected_items:
        qty = st.number_input(f"{item} (Rs {items[item]}/kg):", min_value=1, step=1, key=item)
        item_quantities[item] = qty

# Add to cart button
if st.button("Add Selected Items to Cart"):
    for item, qty in item_quantities.items():
        price = qty * items[item]
        st.session_state.cart.append({
            "item": item,
            "quantity": qty,
            "unit_price": items[item],
            "price": price
        })
    st.success("✅ Items added to cart!")

# Display Cart
if st.session_state.cart:
    st.subheader("🧾 Your Cart")
    total = sum(i['price'] for i in st.session_state.cart)
    gst = total * 0.05
    final_amount = total + gst

    cart_table = {
        "Item": [i["item"] for i in st.session_state.cart],
        "Quantity": [i["quantity"] for i in st.session_state.cart],
        "Unit Price (Rs)": [i["unit_price"] for i in st.session_state.cart],
        "Price (Rs)": [i["price"] for i in st.session_state.cart]
    }

    st.table(cart_table)

    st.markdown("---")
    st.markdown(f"**Subtotal:** Rs {total}")
    st.markdown(f"**GST (5%):** Rs {gst:.2f}")
    st.markdown(f"### 🧾 Final Amount: Rs {final_amount:.2f}")
    st.markdown("---")

    if st.button("Generate Bill"):
        st.subheader("🧾 Bill Receipt")
        st.text(f"Name: {name}")
        st.text(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        st.markdown("---")
        for i, entry in enumerate(st.session_state.cart):
            st.text(f"{i+1}. {entry['item']} - {entry['quantity']}kg - Rs {entry['price']}")
        st.markdown("---")
        st.text(f"Total: Rs {total}")
        st.text(f"GST (5%): Rs {gst:.2f}")
        st.text(f"Final Amount: Rs {final_amount:.2f}")
        st.success("🎉 Thank you for shopping at Tharun Mart!")

# Clear Cart
if st.button("Clear Cart"):
    st.session_state.cart = []
    st.success("🗑️ Cart cleared.")
