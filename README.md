
# AI Holiday Planner

An AI-powered holiday planning application developed using Python and Google's Gemini AI.

## Project Overview

The AI Holiday Planner is a desktop application designed to help users explore public holidays across different countries. It retrieves official holiday information and uses Google's Gemini AI to generate cultural and historical guides for selected holidays.

The project was developed during my industrial training at the National Centre for Artificial Intelligence and Robotics (NCAIR).

## Features

- Retrieve public holidays by country and year.
- Generate AI-powered cultural and historical guides.
- Explore holiday traditions, customs, and origins.
- View appropriate greetings associated with different holidays.
- Interactive desktop interface.

## Technologies Used

- Python
- Tkinter
- Google Gemini 2.5 Flash
- Google GenAI SDK
- Nager.Date API
- Regular Expressions
- Python-dotenv

## Project Structure

```text
ai-holiday-planner/
├── app.py
├── services.py
├── models.py
├── utils.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── data/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd ai-holiday-planner
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your Gemini API key

Create a `.env` file in the project directory and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

### 4. Run the application

```bash
python app.py
```

## APIs Used

- [Nager.Date API](https://date.nager.at/)
- [Google Gemini API](https://ai.google.dev/)

## Security

The Gemini API key is stored in an environment variable and is not included in the public repository.

## Author

Developed by Ponsah Moses Tali.

Mechatronics Engineering Student  
Bells University of Technology

## Acknowledgement

Developed as part of my industrial training experience at the National Centre for Artificial Intelligence and Robotics (NCAIR).
