# SauceDemo Automation Project

## Project Description
This project is an automated testing framework for the SauceDemo web application using Python, Selenium WebDriver, and Pytest.

It uses the Page Object Model (POM) design pattern to organize page interactions and improve test maintainability.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- Google Chrome
- Page Object Model (POM)
- OpenPyXL
- Python-docx

## Project Structure

```text
SauceDemo_Automation_Project/
├── config/
├── pages/
├── tests/
├── utilities/
├── TEST_CASES/
├── DOCUMENTATION/
├── TEST_REPORTS/
├── BUG_REPORTS/
├── PRESENTATION/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── run_project.py
└── generate_documents.py
```

## Installation

1. Clone or download this repository.
2. Open the project folder in your IDE.
3. Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Automated Tests

Run all automated tests:

```bash
python -m pytest
```

Or use the project execution script:

```bash
python run_project.py
```

## Generating Project Documentation

Run:

```bash
python generate_documents.py
```

## Test Modules
- Login Testing
- Inventory Testing
- Cart Testing
- Checkout Testing
- Order Testing
- Logout Testing

## Reports and Documentation
Generated test execution reports, documented test cases, defect logs, and project documentation are organized into their respective folders.

## Project Purpose
This project demonstrates the application of automated software testing, Selenium WebDriver, Pytest, and the Page Object Model in testing a web application.
