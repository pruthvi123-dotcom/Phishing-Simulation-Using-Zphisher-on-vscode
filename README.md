# Instagram Login - Credential Capture Demo

A simple educational demonstration of a fake Instagram login page that captures user credentials and displays them on the server terminal without any visible popups on the webpage.

## Features

✅ Clean Instagram-like login interface  
✅ No popup messages or alerts on the webpage  
✅ Credentials captured silently in the background  
✅ Real-time terminal output showing captured credentials  
✅ Form auto-clears after submission  
✅ Console logging for debugging  

## Project Structure

```
mini/
├── index.html        # Instagram login page UI
├── script.js         # Frontend logic for credential capture
├── style.css         # Styling for the login page
├── server.py         # Python server that captures and displays credentials
├── test_capture.py   # Test script for verifying server endpoint
└── README.md         # This file
```

## Installation & Setup

### Prerequisites

- Python 3.x installed
- A web browser

### Steps

1. **Navigate to the project directory:**
   ```bash
   cd "c:\Users\CHELUVEGOWDA\OneDrive\Desktop\mini"
   ```

2. **Start the Python server:**
   ```bash
   python server.py
   ```

   Expected output:
   ```
   🚀 Server is running on http://localhost:3000
   📝 Credentials will be displayed here when users log in
   ```

3. **Open the login page in your browser:**
   ```
   http://localhost:3000
   ```

## How It Works

1. **User enters credentials** in the login form (username/email and password)
2. **Frontend JavaScript** (script.js) captures the input
3. **POST request sent** to the Python server at `/capture` endpoint
4. **Server receives** the credentials via JSON
5. **Terminal displays** the captured credentials in a formatted box:
   ```
   ╔════════════════════════════════════════╗
   ║    CREDENTIALS CAPTURED              ║
   ╚════════════════════════════════════════╝
   Username: user@example.com
   Password: password123
   Timestamp: 2026-04-23T06:10:26.120Z
   ════════════════════════════════════════
   ```
6. **Browser form clears** after successful submission

## Files Explained

### index.html
- Contains the Instagram-styled login form
- Includes input fields for username and password
- References external CSS and JavaScript files

### script.js
- Handles the `login()` function triggered by the "Log In" button
- Sends credentials to the server via `fetch()` API
- Logs to browser console for debugging
- Automatically redirects to correct server origin if needed
- No visible alerts or popups on the webpage

### style.css
- Provides Instagram-like styling
- Clean, minimal design with proper form layout

### server.py
- HTTP server running on `localhost:3000`
- Serves static files (HTML, CSS, JS)
- Handles POST requests to `/capture` endpoint
- Parses JSON data containing username, password, timestamp
- Prints credentials to terminal with formatted output
- Supports CORS for cross-origin requests

## Usage Example

```bash
# Terminal 1: Run the server
python server.py

# Terminal 2 or Browser:
# Open http://localhost:3000
# Enter any credentials (e.g., test@example.com / password123)
# Click "Log In"

# Terminal 1 output:
# Received POST /capture
# ╔════════════════════════════════════════╗
# ║    CREDENTIALS CAPTURED              ║
# ╚════════════════════════════════════════╝
# Username: test@example.com
# Password: password123
# Timestamp: 2026-04-23T06:XX:XX.XXXZ
# ════════════════════════════════════════
```

## Browser Console

Press **F12** in the browser to open Developer Tools and check the Console tab for:
- Credential capture logs
- Server response messages
- Any fetch errors

## Stopping the Server

Press **Ctrl + C** in the terminal where `python server.py` is running.

## Educational Purpose

This project demonstrates:
- How fake login pages can capture credentials silently
- Frontend-to-backend credential transmission
- HTTP POST requests and JSON data handling
- CORS (Cross-Origin Resource Sharing)
- Server-side logging capabilities

---

**Note:** This is a demonstration project for educational purposes. Never use this technique maliciously or without explicit permission.
