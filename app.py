import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AIzaSyA-5XLb_ft2nFQPFGpxW8uqDxBLWsk3hLw")
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_itinerary(destination, days, nights):

    # Start a new chat session with the model
    chat_session = model.start_chat(
        history=[
            {
                "role": "user",
                "parts": [
                    f"write me a travel itinerary to {destination} for {days} days and {nights} nights",
                ],
            },
        ]
    )

    # Send message and get response
    response = chat_session.send_message(
        f"Create a detailed travel itinerary for {days} days and {nights} nights in {destination}."
    )

    # Return generated text
    return response.text

def main():
    st.title("AI Travel Itinerary Generator")

    # Get user inputs
    destination = st.text_input("Enter your desired destination:")
    days = st.number_input("Enter the number of days:", min_value=1)
    nights = st.number_input("Enter the number of nights:", min_value=0)

    # Generate button
    if st.button("Generate Itinerary"):
        if destination.strip() and days > 0 and nights >= 0:
            try:
                itinerary = generate_itinerary(destination, days, nights)
                st.text_area("Generated Itinerary:", value=itinerary, height=300)
            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.error("Please make sure all inputs are provided and valid.")


if __name__ == "__main__":
    main()