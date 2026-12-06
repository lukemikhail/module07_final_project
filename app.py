
import os

import streamlit as st

from chatbot import SupportChatbot
from database import (
    all_orders,
    approve_request,
    create_tables,
    product_names,
    restock,
    status_report,
    waiting_requests,
)
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import INSTRUCTIONS, MODEL_NAME
from toolbox import Toolbox

DB_FILE = os.path.join(os.path.dirname(__file__), "coastal.db")

st.set_page_config(page_title="Coastal Outfitters", page_icon="🏕️")
st.title("Coastal Outfitters")
st.caption("Sunny Customer Support and Staff Dashboard")

create_tables(DB_FILE)


def create_bot():
    tools = Toolbox(DB_FILE)
    ollama_model = OllamaModel(MODEL_NAME)
    backup_model = KeywordModel()
    model = FallbackModel(ollama_model, backup_model)
    return SupportChatbot("Sunny", INSTRUCTIONS, tools, model)


if "bot" not in st.session_state:
    st.session_state.bot = create_bot()
    st.session_state.messages = []


chat_tab, staff_tab = st.tabs(["Chat with Sunny", "Staff Dashboard"])

with chat_tab:
    st.subheader("Chat with Sunny")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_message = st.chat_input("Ask Sunny a question...")

    if user_message:
        st.session_state.messages.append(
            {"role": "user", "content": user_message}
        )

        response = st.session_state.bot.respond(user_message)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

        st.rerun()


with staff_tab:
    st.subheader("Order Status Report")
    st.dataframe(status_report(DB_FILE), use_container_width=True)

    st.divider()
    st.subheader("All Orders")
    st.dataframe(all_orders(DB_FILE), use_container_width=True)

    st.divider()
    st.subheader("Pending Address Change Requests")

    requests = waiting_requests(DB_FILE)

    if requests:
        for request in requests:
            st.write(
                f"Request #{request['number']} - "
                f"Order {request['order_id']} - "
                f"New address: {request['new_value']}"
            )

            if st.button(
                f"Approve request #{request['number']}",
                key=f"approve_{request['number']}",
            ):
                result = approve_request(DB_FILE, request["number"])
                st.success(result)
                st.rerun()
    else:
        st.write("There are no pending requests.")

    st.divider()
    st.subheader("Update Product Stock")

    names = product_names(DB_FILE)

    if names:
        selected_product = st.selectbox("Select a product", names)
        new_stock = st.number_input(
            "New stock quantity",
            min_value=0,
            step=1,
        )

        if st.button("Update Stock"):
            restock(DB_FILE, selected_product, int(new_stock))
            st.success(f"Updated stock for {selected_product}.")
            st.rerun()

