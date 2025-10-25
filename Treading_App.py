import streamlit as st

st.set_page_config(
    page_title = "Trading App",
    page_icon = "chart_with_downwards_trend:",
    layout = "wide"
)

st.title("Trading Guide App :bar_chart:")

st.header("We provide the Greatest platform for you to callect all information prior to investing in stocks.")

st.image("app.png")

st.markdown("## We provide the following services:")

st.markdown("### :one: Stock Information")
st.write("Through this page, you can see all the information about stock. ")

st.markdown("### :two: Stock Prediction")
st.write("You can explore predicted closing prices for the next 30 days based on historical stock data and advanced forcasting models. use")

st.markdown('### :three: CAPM Return')
st.write("Discover how the capital Asset Pricing Model (CAPM) calculates the expected return of different stocks assets based on its on its risk")

st.markdown('### :four: CAPM Beta')
st.write("Calculates Beta and Expected Return for  Individual Stocks.")