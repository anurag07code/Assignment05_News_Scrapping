# 📰 Google News RSS Scraper & Dashboard

A lightweight **Flask** web application that aggregates real-time news from Google News using the official RSS feed for the Indonesia (English) region. The application fetches headlines, sources, and publication dates, displaying them in a modern web dashboard and automatically backing up the data to a CSV file.

---

## ✨ Features
* **RSS Integration:** Uses `feedparser` for stable data retrieval (more reliable than HTML scraping).
* **Real-Time Updates:** Fetches the latest 20 stories every time the page is refreshed.
* **Auto-Archive:** Automatically saves every batch of scraped news to `scraped_news.csv`.
* **Responsive UI:** A clean, modern dashboard for reading news headlines.
* **Development Ready:** Configured for easy setup in VS Code.

---

## 🛠️ Prerequisites
Before running the project, ensure you have the following installed:
* **Python 3.8+**
* **pip** (Python package manager)
* **VS Code** (Recommended IDE)

---

## 🚀 Getting Started

### 1. Clone or Create the Project Folder
Open your terminal or VS Code and create your project directory:
```bash
mkdir google-news-scraper
cd google-news-scraper