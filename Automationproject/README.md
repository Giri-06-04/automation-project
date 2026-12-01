# ParaBank Automation Testing Project

## Project Overview

This project is an automation testing framework developed to test the ParaBank banking application using Python, Selenium WebDriver, and Pytest.

The main purpose of this project is to automate important banking functionalities such as registration, login, account opening, fund transfer, bill payment, transaction search, updating contact information, loan requests, and logout.

The project follows the **Page Object Model (POM)** design pattern to make the automation framework easy to maintain, reusable, and organized.

## Application Under Test

- **Application Name:** ParaBank
- **Application URL:** https://parabank.parasoft.com/parabank/index.htm
- **Testing Type:** Automation Testing
- **Automation Tool:** Selenium WebDriver
- **Programming Language:** Python
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Browser:** Google Chrome

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML Reports
- Logging
- ConfigParser
- Chrome WebDriver

## Project Structure

```text
Automationproject/
│
├── .venv/
├── config/
├── logs/
│   └── automation.log
│
├── pageObjects/
│   ├── __init__.py
│   ├── base_page.py
│   ├── dashboard_page.py
│   ├── login_page.py
│   └── registration_page.py
│
├── reports/
├── screenshots/
│
├── testCases/
│   ├── __init__.py
│   ├── login_test.py
│   └── registration_test.py
│
├── testData/
│
├── utilities/
│   ├── __init__.py
│   ├── logger.py
│   └── read_config.py
│
├── config.ini
├── conftest.py
├── main.py
├── requirements.txt
└── test_logger.py
```

## Features Automated

The following application functionalities are covered in this project:

1. User Registration
2. User Login
3. Account Opening
4. Account Overview
5. Fund Transfer
6. Bill Payment
7. Find Transactions
8. Update Contact Information
9. Loan Request
10. User Logout
11. Logging and Screenshot Capture

## Framework Explanation

### 1. Page Object Model (POM)

Page Object Model is a design pattern used in Selenium automation testing. In this pattern, each application page is maintained in a separate class.

It helps to reduce code duplication and makes the framework easier to maintain.

### 2. Base Page

The Base Page class contains common reusable methods such as:

- Click an element
- Enter text
- Get text
- Check element visibility
- Get current URL
- Get page title
- Wait for an element
- Get attribute
- Scroll to an element

### 3. Page Object Classes

Page object classes contain the locators and methods required to interact with individual application pages.

- `login_page.py` – Handles login functionality.
- `registration_page.py` – Handles user registration.
- `dashboard_page.py` – Handles dashboard-related operations.

### 4. Pytest

Pytest is used to execute the automation test cases. It provides fixtures, test discovery, assertions, and test execution options.

### 5. Configuration File

The `config.ini` file stores application and browser configuration details such as:

- Application URL
- Browser name
- Username
- Password
- Implicit wait
- Explicit wait
- Report path
- Screenshot path

### 6. Logging

Logging is used to record test execution information. It helps to understand the execution flow and identify errors.

### 7. Screenshots

Screenshots are captured during test execution to maintain evidence of application behavior and test failures.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Open the Project Folder

```bash
cd Automationproject
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 6: Run the Test Cases

To execute all test cases:

```bash
pytest -v -s
```

To execute a specific test file:

```bash
pytest testCases/login_test.py -v -s
```

To execute the registration test:

```bash
pytest testCases/registration_test.py -v -s
```

## Generate HTML Test Report

Install the HTML report plugin if it is not already included in your requirements:

```bash
pip install pytest-html
```

Run the following command to generate the HTML report:

```bash
pytest -v -s --html=reports/report.html --self-contained-html
```

After execution, open `reports/report.html` in a browser to view the report.

## Test Execution and Reporting

During execution:

- Pytest discovers and runs the test cases.
- Selenium interacts with the ParaBank application.
- Logs record important execution information.
- Screenshots are captured where configured.
- The HTML report displays the execution results.

Actual pass and fail counts depend on the test execution.

## Advantages of This Framework

- Reusable page methods.
- Organized project structure.
- Easy maintenance using POM.
- Centralized configuration.
- Logging support.
- Screenshot capture.
- Pytest-based test execution.
- HTML test reporting.

## Future Enhancements

- Add more test cases for banking functionalities.
- Improve test data management.
- Add stronger assertions for every test.
- Use explicit waits instead of fixed delays.
- Add cross-browser testing.
- Integrate the framework with Jenkins.
- Add automatic screenshot capture on test failures.

## Author

**Project:** ParaBank Automation Testing

**Tools:** Python, Selenium WebDriver, Pytest

**Design Pattern:** Page Object Model (POM)
