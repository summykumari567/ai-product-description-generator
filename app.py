import streamlit as st
from src.generator import generate_description

st.set_page_config(page_title="AI Product Description Generator")

st.title("🛍️ AI Product Description Generator")

product_name = st.text_input("Product Name")

category = st.text_input("Category")

features = st.text_area(
    "Product Features",
    placeholder="Example:\n- 5000mAh Battery\n- Fast Charging\n- AMOLED Display"
)

tone = st.selectbox(
    "Writing Tone",
    ["Professional", "Marketing", "Friendly", "Luxury", "Minimal"]
)

if st.button("Generate Description"):

    if product_name and category and features:

        result = generate_description(
            product_name,
            category,
            features,
            tone
        )

        st.subheader("Generated Description")

        st.write(result)

    else:
        st.warning("Please fill all fields.")