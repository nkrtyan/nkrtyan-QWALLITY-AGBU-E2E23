# DuckDuckGo Search Automation (POM + Logging) - Lesson 38

This project automates functional UI testing for the [DuckDuckGo](https://duckduckgo.com) search engine using **Python**, **Selenium WebDriver**, the **Page Object Model (POM)** design pattern, and Python's built-in **`logging`** module.

## Project Structure

```text
lesson_38/
├── Pages/
│   ├── home_serche.py      # Home page locators, input verification, and search actions
│   └── resault.py          # Results page locators, relevance filtering, and empty-state checks
├── Test_Data/
│   └── data.py             # Centralized URL and test input data (valid & nonsense queries)
├── Tests/
│   ├── negative.py         # Negative test case (nonsensical/non-existent query)
│   └── positive.py         # Positive test case (valid query + result relevance verification)
├── helper.py               # Base Page wrapper methods and centralized logging configuration
├── test_execution.log      # Auto-generated execution log file
└── README.md               # Project documentation
```

## Prerequisites

1. Python 3.x installed
2. Google Chrome browser installed
3. Install Selenium:
   ```bash
   pip install selenium
   ```

## How to Run the Tests

Execute the test scripts from the root `lesson_38` directory:

* **Run Positive Test Case:**
  ```bash
  python Tests/positive.py
  ```

* **Run Negative Test Case:**
  ```bash
  python Tests/negative.py
  ```

## Test Cases & Validations Covered

### 1. Positive Search (`Tests/positive.py`)
* **Navigation:** Opens `https://duckduckgo.com`.
* **Input Validation:** Types a valid query (`Python Selenium`) and verifies that the `value` attribute inside the search input field strictly matches the entered text before submitting.
* **Search Execution:** Clicks the search submit button.
* **Result & Relevance Filtering:** Verifies that search results are displayed, the top returned results contain keywords from the queried text, and the page title updates accordingly.

### 2. Negative Search (`Tests/negative.py`)
* **Navigation:** Opens `https://duckduckgo.com`.
* **Input Validation:** Types a nonsensical string with special characters (`asdkjhasdkjhasd981273981273!@#$%^&*zxcvbnm`) and confirms the search input accepts and retains the exact characters.
* **Search Execution:** Clicks the search submit button.
* **Empty-State & Persistence Validation:** Confirms that no false search results are rendered, the `"No results found"` message is displayed, and the search input on the results page retains the original query.

## Logging
All `print()` statements have been replaced with Python's `logging` module (configured in `helper.py`). Every step, assertion check, and error (`INFO`, `WARNING`, `ERROR`, `CRITICAL`) is displayed in the console and saved to **`test_execution.log`** for easy debugging and demo review.
