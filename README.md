# 🌦 SkyCast Nimbus

## 🌀 About SkyCast Nimbus
SkyCast Nimbus is a Python desktop application that lets you check the weather for any city in real time.  
It uses the OpenWeatherMap API to fetch live data and displays it in a simple Tkinter GUI.  
Enter a city name, click search, and the app shows temperature, humidity, wind speed, and conditions in a clean layout.

The name combines **SkyCast** (forecasting the sky) with **Nimbus** (a type of cloud), reflecting the app’s purpose: turning the atmosphere into clear, accessible information.

---

## ⚙️ Code Breakdown

### Imports
- `requests` → sends HTTP requests to the weather API.  
- `tkinter` → builds the GUI window and widgets.  
- `messagebox` → shows error/info popups when needed.  

### API Key
- A unique key from OpenWeatherMap (`API_KEY`) is required to authenticate requests.  
- Without it, the app cannot fetch weather data.  

### get_weather() function
- Triggered when the user clicks the **Search** button.  
- Steps inside the function:  
  1. Reads the city name from the input field.  
  2. Validates input (shows error if empty).  
  3. Builds the API request URL dynamically.  
  4. Sends the request and parses the JSON response.  
  5. If successful (`cod == 200`):  
     - Extracts temperature, humidity, wind speed, and condition.  
     - Updates the GUI labels with these values.  
  6. If unsuccessful: shows an error popup with the API’s message.  
  7. Handles exceptions (like network errors) gracefully.  

### Main Window Setup
- Creates the Tkinter window (`window = tk.Tk()`).  
- Sets title to “Weather App.”  
- Fixes window size (`420x300`) and disables resizing for a clean look.  

### Top Input Section
- Displays the app title at the top.  
- Provides an entry box for city names.  
- Includes a **Search** button linked to `get_weather()`.  

### Result Display Section
- Uses a helper function `row()` to create static labels (City, Temperature, Humidity, Wind Speed, Condition).  
- Dynamic labels (`val_city`, `val_temp`, `val_humidity`, `val_wind`, `val_condition`) start with “-” and update when new data arrives.  

### Application Loop
- `window.mainloop()` keeps the app running until the user closes it.  

---

## 🖥️ Features
- Real‑time weather data from OpenWeatherMap.  
- Error handling for invalid city names or network issues.  
- Clean, minimal GUI with clear labels and values.  
- Lightweight design — only requires `requests` and `tkinter`.  

---

## 🚀 Getting Started
1. Clone the repository.  
2. Install dependencies:  
   ```bash
   pip install requests
