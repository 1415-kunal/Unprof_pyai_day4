# 🌤️ Weather CLI Application

A simple and beginner-friendly **Command Line Interface (CLI)** application built using **Python** and the **Requests** library. This application fetches real-time weather information for any city using the **WeatherAPI** service.

---

## 📌 Features

- 🌍 Search weather by city name
- 🌡️ Display current temperature
- 🥵 Display "Feels Like" temperature
- 💧 Show humidity
- 🌬️ Show wind speed
- ☁️ Display weather condition
- 🌎 Show city, region, and country
- ❌ Handles invalid city names
- ⚠️ Handles internet and API errors gracefully

---

## 🛠️ Technologies Used

- Python 3
- Requests Library
- WeatherAPI
- JSON

---

## 📂 Project Structure

```
Weather_CLI_App/
│
├── code.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/unprof.git
```

---

### 2️⃣ Navigate to the project folder

```bash
cd day4
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Get a Free API Key

1. Visit **https://www.weatherapi.com/**
2. Create a free account.
3. Copy your API key.
4. Replace the API key in `code.py`:

```python
API_KEY = "YOUR_API_KEY"
```

---

### 5️⃣ Run the application

```bash
python code.py
```

---

## 💻 Example Output

```
=============================================
🌤️ WEATHER CLI APPLICATION
=============================================

Enter City Name (or 'exit'): Pune

=============================================
         WEATHER REPORT
=============================================
City           : Pune
Region         : Maharashtra
Country        : India
Temperature    : 29°C
Feels Like     : 32°C
Humidity       : 74%
Condition      : Partly cloudy
Wind Speed     : 15 km/h
Pressure       : 1009 mb
=============================================
```

---

## ❌ Error Handling

The application gracefully handles:

- Invalid city names
- Internet connection errors
- API request timeouts
- Invalid API keys
- Other request exceptions

---

## 📚 Concepts Covered

- Using the `requests` library
- Sending GET requests
- Working with APIs
- Parsing JSON responses
- Exception handling
- Python functions
- Loops
- Dictionaries
- User input handling

---

## 📦 Requirements

```
requests
```

Install using:

```bash
pip install requests
```

---

## 🎯 Learning Outcomes

By completing this project, you will learn how to:

- Consume REST APIs using Python
- Send HTTP GET requests
- Parse JSON data
- Handle API errors
- Build a menu-driven CLI application
- Write clean and modular Python code

---

## 👨‍💻 Author

**Kunal Walunj**

B.Tech Student | AI & Data Science Enthusiast

---

## ⭐ GitHub

If you found this project useful, consider giving it a ⭐ on GitHub!
