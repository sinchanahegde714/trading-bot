import streamlit as st
from bot.orders import place_order
from bot.validators import validate_order

# API Keys (same as CLI)
API_KEY = "91bo8IJMzrOxfNFtUl7NFbVzmtoqqukbdIsntD4NVI3j1NzF0Cvb0FUYKacmMYpa"
API_SECRET = "jp94Nbiq3f1dpmBPC6LDCWhgArRn0gqX7vBd2WCAUhJpulWu22zDpTfKmoVMjVry"

# Page configuration
st.set_page_config(
    page_title="Trading Bot",
    page_icon="📈",
    layout="centered"
)

# Custom dark theme styling
st.markdown("""
<style>

/* Main background */
body {
    background-color: #0e1117;
}

.stApp {
    background-color: #0e1117;
}

/* Make all text white */
html, body, [class*="css"] {
    color: white;
}

/* Title styling */
h1 {
    color: #00ff9c;
    text-align: center;
}

/* Labels like Symbol, Side, Quantity */
label {
    color: white !important;
    font-weight: 500;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input,
.stSelectbox div {
    background-color: #1c1f26;
    color: white;
}

/* Button styling */
.stButton>button {
    background-color: #00ff9c;
    color: black;
    font-weight: bold;
    border-radius: 6px;
}

</style>
""", unsafe_allow_html=True)

st.title("📈 Binance Futures Testnet Trading Bot")

st.markdown(
    "<p style='color:white;'>Place Market or Limit Orders using Binance Futures Testnet</p>",
    unsafe_allow_html=True
)

# Inputs
symbol = st.text_input("Symbol", "BTCUSDT")

side = st.selectbox(
    "Side",
    ["BUY", "SELL"]
)

order_type = st.selectbox(
    "Order Type",
    ["MARKET", "LIMIT"]
)

quantity = st.number_input(
    "Quantity",
    min_value=0.001,
    step=0.001,
    value=0.002
)

price = None

if order_type == "LIMIT":
    price = st.number_input(
        "Price",
        min_value=1.0,
        value=60000.0
    )

# Place order button
if st.button("Place Order"):

    try:

        validate_order(symbol, side, order_type, quantity, price)

        response = place_order(
            API_KEY,
            API_SECRET,
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        st.success("Order sent successfully!")

        st.write("### Order Response")
        st.json(response)

    except Exception as e:

        st.error(f"Order Failed: {str(e)}")