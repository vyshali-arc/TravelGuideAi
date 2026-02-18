import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Set page config FIRST before any other Streamlit commands
st.set_page_config(
    page_title="Travel Itinerary Generator",
    page_icon="🌍",
    layout="wide"
)

# Load environment variables
load_dotenv()

# Configure the API key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("❌ Please set your GOOGLE_API_KEY environment variable in the .env file")
    st.stop()
else:
    genai.configure(api_key=api_key)

def generate_itinerary(destination, days, nights):
    """
    Generate a travel itinerary using the Gemini AI model.
    
    Parameters:
    destination (str): The travel destination
    days (int): Number of days for the trip
    nights (int): Number of nights to stay
    
    Returns:
    str: The generated travel itinerary
    """
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Create a detailed prompt for the itinerary
        prompt = f"""Create a detailed travel itinerary for the following:
        
Destination: {destination}
Duration: {days} days and {nights} nights

Please provide:
1. Day-by-day activities and attractions
2. Recommended local restaurants and dining options
3. Best times to visit each location
4. Transportation tips
5. Budget-friendly tips and recommendations
6. Safety tips and essential information
7. Pack list recommendations

Please format the itinerary in a clear and organized manner."""

        # Generate content
        response = model.generate_content(prompt)
        
        return response.text
    
    except Exception as e:
        return f"Error generating itinerary: {str(e)}"

def main():
    """Main function to run the Streamlit application."""
    
    # Display the title
    st.title("🌍 Travel Itinerary Generator")
    
    # Add a description
    st.markdown("""
    Welcome to the Travel Itinerary Generator! 
    Enter your travel details below, and our AI will create a personalized itinerary just for you.
    """)
    
    # Create a sidebar for input
    st.sidebar.header("Trip Details")
    
    # Get user inputs
    destination = st.sidebar.text_input(
        "Enter your desired destination:",
        placeholder="e.g., Paris, Tokyo, New York"
    )
    
    days = st.sidebar.number_input(
        "Enter the number of days:",
        min_value=1,
        max_value=365,
        value=5,
        step=1
    )
    
    nights = st.sidebar.number_input(
        "Enter the number of nights:",
        min_value=0,
        max_value=365,
        value=4,
        step=1
    )
    
    # Create columns for better UI layout
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Trip Summary")
        if destination:
            st.info(f"""
            **Destination:** {destination}
            **Days:** {days}
            **Nights:** {nights}
            """)
        else:
            st.warning("Please enter a destination")
    
    # Generate button
    if st.sidebar.button("Generate Itinerary", use_container_width=True):
        if destination.strip() and days > 0 and nights >= 0:
            st.markdown("---")
            st.markdown("### Generated Itinerary")
            
            # Show a loading spinner
            with st.spinner("🤔 Generating your personalized itinerary..."):
                itinerary = generate_itinerary(destination, days, nights)
            
            if itinerary and not itinerary.startswith("Error"):
                st.success("✅ Itinerary generated successfully!")
                st.markdown(itinerary)
                
                # Add a download button
                st.download_button(
                    label="📥 Download Itinerary as Text",
                    data=itinerary,
                    file_name=f"{destination}_itinerary.txt",
                    mime="text/plain"
                )
            else:
                st.error(itinerary)
        else:
            st.error("❌ Please make sure all inputs are provided and valid.")
            st.info("Destination must not be empty, days must be at least 1, and nights must be 0 or more.")

if __name__ == "__main__":
    main()
