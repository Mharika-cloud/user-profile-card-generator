# User Profile Card Generator

![Project Banner](assets/logo.png)

## 📌 Project Overview
The **User Profile Card Generator** is a professional, production-ready Streamlit web application. It allows users to input their personal and professional details into a beautifully designed form. Upon validation, it generates a stunning, responsive, and modern profile card featuring glassmorphism design, which users can then download in multiple formats (HTML, JSON, TXT).

## ✨ Features
- **Beautiful Landing Page**: A visually appealing start page with project details.
- **Dynamic User Form**: Collects all essential information (Name, Profession, Bio, Contact, Links).
- **Form Validation**: Strict checks for Required fields, Email format, Phone format, and URL formats.
- **Premium Profile Card**: Modern glassmorphism UI, rounded corners, soft shadows, and hover effects.
- **Image Handling**: Automatic fallback to a default avatar if the provided Image URL is invalid or empty.
- **Dark / Light Mode**: Built-in toggle to switch between a sleek dark mode and clean light mode.
- **Download Options**: Save your profile data as a JSON file, a simple TXT summary, or a fully styled standalone HTML card.
- **Responsive Layout**: Designed to look great on all devices.
- **Sidebar Navigation**: Easy navigation between Home, Generator, and About sections.

## 🛠 Technology Stack
- **Python 3**: Core language.
- **Streamlit**: Web framework for building the application.
- **Pillow (PIL)**: Image processing and handling.
- **Requests**: Fetching profile images from URLs.
- **streamlit-option-menu**: Custom sidebar navigation.
- **CSS / HTML**: Custom styling to achieve the glassmorphism and modern aesthetics.

## 📂 Folder Structure
```text
User_Profile_Card_Generator/
│
├── app.py                # Main Streamlit application
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
├── assets/               # Static assets folder
│   ├── logo.png          # App logo
│   └── default_avatar.png# Fallback avatar image
│
└── .streamlit/
    └── config.toml       # Streamlit configuration (Wide layout & Theming)
```

## ⚙️ Installation & Requirements

Ensure you have Python 3.8+ installed. 

1. Clone or download the repository.
2. Open a terminal/command prompt in the project folder.
3. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 How to Run

After installing the dependencies, run the application using Streamlit:
```bash
streamlit run app.py
```
This will open the application in your default web browser (typically at `http://localhost:8501`).

## 📸 Screenshots
*(Placeholder for Screenshots)*

- **Home Page**: ...
- **Generator Form**: ...
- **Generated Profile Card**: ...

## 🔮 Future Enhancements
- Integration with LinkedIn API for auto-filling details.
- More customizable card templates and color themes.
- Direct sharing to social media platforms.
- PDF Download support.
- User authentication to save and manage multiple profiles.
