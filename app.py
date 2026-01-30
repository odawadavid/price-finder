# Import required libraries
import pandas as pd, streamlit as st

# Load data into streamlit
st.set_page_config(page_title='Product Finder', layout='centered')

@st.cache_data
def load_data():
    return pd.read_csv("C:/Users/admin/OneDrive/Desktop/WebScraping/nikon_camera.csv")

df = load_data()

# Users should know what product they're searching for
item_name = 'Nikon Cameras and its relevant accessories'
st.title(item_name)
st.caption('Compare prices across different listings')

# Build search UI: Search with price range filter
price = df.Price
st.subheader("Set your budget")

min_price = st.number_input(
    "Minimum price",
    min_value=int(price.min()),
    max_value=int(price.max()),
    value=int(price.min())
)

max_price = st.number_input(
    "Maximum price",
    min_value=int(price.min()),
    max_value=int(price.max()),
    value=int(price.max())
)


# Filter by price
filtered_df = df[
(df.Price >= min_price) &
(df.Price <= max_price)
]

# Sort results (the cheapest first)
filtered_df = filtered_df.sort_values('Price')

# Display results with links
st.write(f"{len(filtered_df)} listings found.")
for i, row in filtered_df.iterrows():
    st.markdown(f"Option {i+1}")
    st.write(f"💰 Price: KSh {int(row.Price):,}")
    st.markdown(f"🔗 [View listing]({row.Link})")
    st.divider()