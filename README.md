# 🏠 Zillow Data Scraper & Google Form Automation

A Python automation project that scrapes property listing data from Zillow using BeautifulSoup and automatically submits the collected data into a Google Form using Selenium and Undetected ChromeDriver.

This project demonstrates:
- Web scraping
- Browser automation
- HTML parsing
- Form automation
- Dynamic web interaction
- Data extraction pipelines

---

# 📂 Project Structure

```bash
├── main.py          # Main scraping and automation script
├── .env             # Stores URLs and browser profile path
├── requirements.txt # Project dependencies
```

---

# 🚀 Features

## ✅ Zillow Data Scraping
- Scrapes:
  - Property prices
  - Property addresses
  - Listing links
- Uses:
  - BeautifulSoup
  - Requests

---

## ✅ Data Cleaning
- Cleans raw pricing text
- Removes unnecessary symbols and formatting
- Extracts structured property data

---

## ✅ Google Form Automation
Automatically:
- Opens Google Form
- Fills property details
- Submits responses
- Opens next response form

---

## ✅ Browser Automation
Uses:
- Selenium
- Undetected ChromeDriver

to reduce bot detection while automating browser interactions.

---

## ✅ Persistent Browser Session
Supports:
- Custom Chrome user profile
- Saved sessions and cookies

---

# 🛠️ Technologies Used

- Python
- BeautifulSoup4
- Selenium
- Undetected ChromeDriver
- Requests
- dotenv

---

# ▶️ How to Run

## 1. Clone the Repository

```bash
git clone <https://github.com/Nilansh90/Scarpe-and-Automate.git>
cd zillow-form-automation
```

---

## 2. Install Dependencies

```bash
pip install beautifulsoup4 selenium requests python-dotenv undetected-chromedriver
```

---

## 3. Create `.env` File

```env
scrape_url=YOUR_ZILLOW_URL
form_url=YOUR_GOOGLE_FORM_URL
DATA_PATH=YOUR_CHROME_USER_DATA_PATH
```

---

## 4. Run the Script

```bash
python main.py
```

---

# ⚙️ Current Automation Workflow

1. Fetch Zillow listing page
2. Parse HTML using BeautifulSoup
3. Extract:
   - Prices
   - Addresses
   - Links
4. Launch Chrome using Selenium
5. Open Google Form
6. Fill scraped data automatically
7. Submit form
8. Repeat for all listings

---

# 🧠 Concepts Practiced

- Web Scraping
- HTML Parsing
- CSS Selectors
- XPath Selectors
- Browser Automation
- Form Automation
- Data Cleaning
- Dynamic Element Handling
- Automation Pipelines

---

# 🔥 Future Improvements

- Export data to CSV/Excel
- Add database integration
- Add multi-page scraping
- Add headless mode
- Add duplicate detection
- Add dashboard visualization
- Deploy as automation service

---

# ⚠️ Disclaimer

This project is built for:
- Educational purposes
- Learning web scraping and automation
- Understanding Selenium + BeautifulSoup workflows

Please respect the terms of service of any website you scrape.

---

# 👨‍💻 Author

Built by **Nilansh Choubisa** while learning Python automation, scraping, and browser workflows.

---