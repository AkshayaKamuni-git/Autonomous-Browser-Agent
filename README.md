# Autonomous Browser Agent

## Overview

Autonomous Browser Agent is a Python-based browser automation project developed using Playwright. The application automates common web browsing tasks such as searching on Google, searching products on Amazon and Flipkart, capturing screenshots, and saving the collected results in JSON format.

The project demonstrates browser automation techniques and backend programming concepts through an easy-to-use command-line interface.

---

## Features

* Launches a Chromium browser automatically.
* Searches Google for a specified query.
* Searches products on Amazon.
* Searches products on Flipkart.
* Extracts the first product title (when available).
* Captures screenshots of each website.
* Saves extracted information to a JSON file.
* Handles basic exceptions to prevent unexpected crashes.

---

## Technologies Used

* Python
* Playwright
* BeautifulSoup4
* lxml
* python-dotenv
* JSON

---

## Project Structure

```text
Autonomous-Browser-Agent/
│
├── browser_agent.py
├── main.py
├── requirements.txt
├── .env
├── README.md
├── output/
│   └── results.json
└── screenshots/
```

---

## Installation

1. Clone the repository.

```bash
git clone https://github.com/your-username/Autonomous-Browser-Agent.git
```

2. Open the project folder.

```bash
cd Autonomous-Browser-Agent
```

3. Install the required packages.

```bash
pip install -r requirements.txt
```

4. Install Playwright browsers.

```bash
py -3.12 -m playwright install
```

---

## Running the Project

Run the following command:

```bash
py -3.12 main.py
```

The browser will launch automatically and execute the implemented browser tasks.

---

## Output

The application generates:

* Browser screenshots inside the `screenshots` folder.
* Extracted results in `output/results.json`.

Example:

```json
{
    "Amazon Product": "Wireless Mouse",
    "Flipkart Product": "Wireless Mouse"
}
```

---

## Future Enhancements

* Support natural language task input.
* AI-powered autonomous browser navigation.
* Price comparison across multiple websites.
* Automatic report generation.
* Voice command support.
* Integration with browser agent frameworks.

---

## Learning Outcomes

This project helped in understanding:

* Browser automation using Playwright.
* Backend application development with Python.
* Web interaction and navigation.
* Data extraction from websites.
* JSON file handling.
* Exception handling.
* Automated screenshot capture.

---

## Author

**Akshaya Kamuni**

Computer Science Engineering Student

ACE Engineering College

Hyderabad, Telangana, India
