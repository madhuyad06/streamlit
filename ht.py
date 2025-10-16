import streamlit as st
import random

# --- Configuration for the app (can be moved to a separate config.py) ---
PAGE_TITLE = "Mood Booster & Quote Generator"
PAGE_ICON = "✨" # You can use any emoji here
BACKGROUND_COLOR = "#F0F2F6" # Light gray
PRIMARY_COLOR = "#FF4B4B"   # Streamlit's default red
SECONDARY_COLOR = "#0068C9" # Streamlit's default blue
TEXT_COLOR = "#262730"      # Dark text
QUOTE_BOX_COLOR = "#FFFFFF" # White for quote box
QUOTE_FONT_SIZE = "1.2em"
INSTRUCTION_COLOR = "#6B7280" # Muted gray for instructions

# --- Motivational Quotes Dictionary ---
# You can expand this significantly!
motivational_quotes = {
    "happy": [
        "Happiness is not something ready-made. It comes from your own actions. – Dalai Lama XIV",
        "The best way to cheer yourself up is to try to cheer somebody else up. – Mark Twain",
        "Joy is a net of love by which you can catch souls. – Mother Teresa",
        "Keep your face always toward the sunshine—and shadows will fall behind you. – Walt Whitman",
        "Be happy for this moment. This moment is your life. – Omar Khayyam"
    ],
    "sad": [
        "The only way out of the labyrinth of suffering is to forgive. – John Green",
        "It's okay to not be okay. Just don't stay there. – Unknown",
        "Even the darkest night will end and the sun will rise. – Victor Hugo",
        "Tough times never last, but tough people do. – Robert H. Schuller",
        "This too shall pass. – Persian Adage"
    ],
    "anxious": [
        "Worrying doesn't take away tomorrow's troubles, it takes away today's peace. – Unknown",
        "Do the best you can until you know better. Then when you know better, do better. – Maya Angelou",
        "You are braver than you believe, stronger than you seem, and smarter than you think. – A.A. Milne",
        "Focus on the step in front of you, not the whole staircase. – Unknown",
        "Breath is the power behind all things. – Unknown"
    ],
    "stressed": [
        "Don't stress the could haves. If it should have, it would have. – Unknown",
        "The greatest weapon against stress is our ability to choose one thought over another. – William James",
        "Take a deep breath. It's just a bad day, not a bad life. – Unknown",
        "Eliminate the unnecessary. – Bruce Lee",
        "One of the biggest sources of stress is trying to do too much. – Peter F. Drucker"
    ],
    "motivated": [
        "The only way to do great work is to love what you do. – Steve Jobs",
        "Believe you can and you're halfway there. – Theodore Roosevelt",
        "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
        "It always seems impossible until it's done. – Nelson Mandela",
        "Your time is limited, don't waste it living someone else's life. – Steve Jobs"
    ],
    "neutral": [ # For moods not explicitly covered
        "The journey of a thousand miles begins with a single step. – Lao Tzu",
        "Every moment is a fresh beginning. – T.S. Eliot",
        "The present is the only time over which we have dominion. – Thich Nhat Hanh",
        "Keep your thoughts positive because your thoughts become your words. – Mahatma Gandhi",
        "The best preparation for tomorrow is doing your best today. – H. Jackson Brown Jr."
    ]
}

# --- Function to get a quote based on mood ---
def get_quote(mood):
    mood_lower = mood.lower()
    # Check for direct matches first
    if mood_lower in motivational_quotes:
        return random.choice(motivational_quotes[mood_lower])
    
    # Simple keyword matching for broader coverage
    if any(m in mood_lower for m in ["happy", "joyful", "excited"]):
        return random.choice(motivational_quotes["happy"])
    elif any(m in mood_lower for m in ["sad", "down", "gloomy", "unhappy"]):
        return random.choice(motivational_quotes["sad"])
    elif any(m in mood_lower for m in ["anxious", "nervous", "worried", "scared"]):
        return random.choice(motivational_quotes["anxious"])
    elif any(m in mood_lower for m in ["stressed", "overwhelmed", "tired"]):
        return random.choice(motivational_quotes["stressed"])
    elif any(m in mood_lower for m in ["motivated", "inspired", "energized"]):
        return random.choice(motivational_quotes["motivated"])
    else:
        return random.choice(motivational_quotes["neutral"]) # Default if no specific match

# --- Streamlit App Layout ---
def main():
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout="centered", # Or "wide"
        initial_sidebar_state="collapsed"
    )

    # --- Custom CSS for a beautiful look ---
    st.markdown(f"""
        <style>
            .stApp {{
                background-color: {BACKGROUND_COLOR};
                color: {TEXT_COLOR};
                font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;
            }}
            .css-h5rp1v {{ /* This targets the header for the main content area */
                background-color: {QUOTE_BOX_COLOR};
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.05);
                margin-top: 20px;
                margin-bottom: 20px;
                text-align: center;
                font-size: {QUOTE_FONT_SIZE};
                color: {TEXT_COLOR};
            }}
            .css-1r6dm18 {{ /* This targets st.success background */
                background-color: #E6FFED; /* Light green */
                color: #2F8A4A; /* Dark green */
                border-left: 5px solid #2F8A4A;
            }}
            .stButton>button {{
                background-color: {PRIMARY_COLOR};
                color: white;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 1.1em;
                border: none;
                transition: all 0.3s ease;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            }}
            .stButton>button:hover {{
                background-color: #E63946; /* Slightly darker red on hover */
                transform: translateY(-2px);
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
            }}
            .stTextInput>div>div>input {{
                border-radius: 8px;
                padding: 10px;
                border: 1px solid #D1D5DB;
                box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.075);
            }}
            h1 {{
                color: {SECONDARY_COLOR};
                text-align: center;
                font-size: 2.5em;
                margin-bottom: 0.5em;
            }}
            .instruction-text {{
                color: {INSTRUCTION_COLOR};
                text-align: center;
                font-size: 1.1em;
                margin-bottom: 1.5em;
            }}
            /* Center the quote box itself */
            .quote-container {{
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 150px; /* Ensure some height for the box */
            }}
            .quote-box {{
                background-color: {QUOTE_BOX_COLOR};
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
                margin: 30px auto; /* Center with auto margins */
                text-align: center;
                font-size: {QUOTE_FONT_SIZE};
                color: {TEXT_COLOR};
                max-width: 600px; /* Limit width for readability */
                line-height: 1.6;
                font-weight: 500;
                font-style: italic;
            }}
        </style>
    """, unsafe_allow_html=True)

    # --- Title and Header ---
    st.markdown(f"<h1>{PAGE_ICON} {PAGE_TITLE} {PAGE_ICON}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p class='instruction-text'>Share how you're feeling today, and let me uplift you!</p>", unsafe_allow_html=True)

    # --- Mood Input ---
    col1, col2, col3 = st.columns([1, 2, 1]) # Use columns to center the input
    with col2:
        user_mood = st.text_input("How are you feeling today?", placeholder="e.g., happy, sad, anxious, motivated...")

        # --- Button to get quote ---
        # Center the button using columns as well
        btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 1])
        with btn_col2:
            get_quote_button = st.button("Get My Quote!")

    # --- Display Quote ---
    if get_quote_button and user_mood:
        quote = get_quote(user_mood)
        st.markdown(f"""
            <div class='quote-container'>
                <div class='quote-box'>
                    "{quote}"
                </div>
            </div>
        """, unsafe_allow_html=True)
    elif get_quote_button and not user_mood:
        st.warning("Please tell me how you're feeling first!")

    # Optional: Add a 'Feeling stuck?' section or more options
    st.markdown("---")
    st.markdown(f"<p class='instruction-text'>*Need a different kind of boost?*</p>", unsafe_allow_html=True)
    
    col_opt1, col_opt2 = st.columns(2)
    with col_opt1:
        if st.button("Random Quote (Any Mood)"):
            all_quotes = [q for quotes_list in motivational_quotes.values() for q in quotes_list]
            st.markdown(f"""
                <div class='quote-container'>
                    <div class='quote-box'>
                        "{random.choice(all_quotes)}"
                    </div>
                </div>
            """, unsafe_allow_html=True)
    with col_opt2:
        # Example of another interactive element
        if st.button("Tell me a fact!"):
            facts = [
                "Honey never spoils.",
                "A group of owls is called a parliament.",
                "Octopuses have three hearts.",
                "The Earth's atmosphere is 78% nitrogen.",
                "A 'jiffy' is an actual unit of time: 1/100th of a second."
            ]
            st.info(random.choice(facts))


if __name__ == "__main__":
    main()
