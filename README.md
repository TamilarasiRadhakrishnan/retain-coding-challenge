# 🔗 Retain Coding Challenge - Task 2  
**Build a Simple URL Shortener API using Flask**

---

## 📌 Objective

This is a simple REST API for shortening URLs using Python, Flask, and SQLite. It allows users to:

- Shorten long URLs.
- Retrieve the original URL using the short code.
- Redirect from the short URL to the original URL.

---

## 🏗️ Project Structure

url-shortener/
├── app.py # Main Flask app
├── db.py # Database setup and connection
├── models.py # URL model and DB logic
├── utils.py # Short URL generator function
├── requirements.txt
└── README.md

yaml
Copy
Edit

---

## 🚀 How to Run Locally

1. Navigate to the project directory:
   ```bash
   cd retain-coding-challenge/url-shortener
(Optional) Create and activate a virtual environment:

bash
Copy
Edit
python3 -m venv venv
source venv/bin/activate
Install the required dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Run the Flask app:

bash
Copy
Edit
python app.py
🔌 API Endpoints
1️⃣ Shorten a long URL
POST /shorten
Body (JSON):

json
Copy
Edit
{
  "original_url": "https://example.com/some/long/path"
}
Response:

json
Copy
Edit
{
  "short_url": "http://localhost:5000/abc123"
}
2️⃣ Redirect to original URL
GET /<short_code>

Will automatically redirect to the original URL.

3️⃣ Get original URL (optional debug)
GET /expand/<short_code>
Response:

json
Copy
Edit
{
  "original_url": "https://example.com/some/long/path"
}
🗃️ Database
SQLite database file urls.db stores mappings like:

id	original_url	short_code
1	https://example.com/some/long/path	abc123

⚙ Technologies Used
Python 3

Flask

SQLite

uuid and hashlib (or base62) for generating short codes

🧠 Possible Improvements
Add expiration time for URLs

Rate-limiting or authentication

Custom short codes

Analytics (click count, location, etc.)

Deploy to a platform like Vercel or Render

📌 Note
Make sure port 5000 is available. You can change it inside app.py if needed.

yaml
Copy
Edit
