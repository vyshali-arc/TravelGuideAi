# Travel Itinerary Generator

A Streamlit-based web application powered by Google's Gemini AI that generates personalized travel itineraries based on user preferences.

## Features

- 🌍 Personalized itinerary generation
- 📅 Flexible trip duration (days and nights)
- 🤖 AI-powered recommendations using Gemini Pro
- 💾 Download itineraries as text files
- 🎨 User-friendly web interface

## Project Structure

```
TravelGudieAi/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
└── README.md             # Project documentation
```

## Prerequisites

- Python 3.8 or higher
- Google API Key (from Gemini API)

## Installation

### Step 1: Clone or Create the Project
Navigate to your project folder:
```bash
cd c:\Users\M.Vyshali\OneDrive\Desktop\TravelGudieAi
```

### Step 2: Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Required Libraries
```bash
pip install -r requirements.txt
```

### Step 4: Set Up API Key
1. Get your Google API Key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a `.env` file in the project folder:
```bash
GOOGLE_API_KEY=AIzaSyA_ExfHCkKtr-CwnOhn6E6PInZt8BeaLV8
```

## Running the Application

### Using Command Prompt
```bash
streamlit run app.py
```

### Using Anaconda Prompt
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage

1. **Enter Destination:** Type in your desired travel destination
2. **Set Duration:** Specify the number of days and nights
3. **Generate Itinerary:** Click the "Generate Itinerary" button
4. **Download:** Save the generated itinerary as a text file

## Project Scenarios

### Scenario 1: Individual Travelers
Travelers can quickly generate customized itineraries without extensive research.

### Scenario 2: Travel Agencies
Agencies can automate itinerary creation for multiple clients efficiently.

### Scenario 3: Travel Websites
Blogs and websites can use this to generate fresh, engaging travel content.

## Technologies Used

- **Streamlit** - Web application framework
- **Google Generative AI** - Gemini Pro LLM
- **Python** - Programming language
- **Python-dotenv** - Environment variable management

## API Requirements

This project uses the Google Generative AI API (Gemini). Free tier includes:
- 60 requests per minute
- Limited to text generation

For more details, visit [Google AI Studio](https://makersuite.google.com/)

## Troubleshooting

### API Key Error
- Ensure your API key is correctly set in the `.env` file
- Check that the key is active in Google AI Studio

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Library Installation Issues
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Future Enhancements

- [ ] Multi-language support
- [ ] Budget estimation
- [ ] Weather forecasts for destinations
- [ ] Hotel and flight booking integration
- [ ] User accounts and saved itineraries
- [ ] Image gallery for attractions

## License

This project is open source and available for educational purposes.

## Support

For issues and questions, refer to:
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Google Generative AI Docs](https://ai.google.dev/)
