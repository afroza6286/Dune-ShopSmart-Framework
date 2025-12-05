# Dune ShopSmart – Automated Testing Framework
## Project Structure

```
Dune Mock Framework/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
│
├── utils/
│   ├── config.py
│   ├── element_finder.py
│   ├── universal_locators.py
│   ├── api_client.py
│   └── llm_helper.py
│
├── pages/
│   ├── homepage.py
│   ├── product_page.py
│   └── cart_page.py
│
└── tests/
    ├── frontend/
    │   ├── test_homepage.py
    │   ├── test_product_navigation.py
    │   ├── test_add_to_cart.py
    │
    ├── backend/
    │   └── test_products_api.py
    │
    └── llm/
        ├── test_hallucination.py
        ├── test_safety.py
        └── test_fallback.py
```

## Overview

The project demonstrates end to end automation capability using three major testing domains:

### 1. Frontend UI Testing (Selenium + Pytest)
The framework uses a Page Object Model structure, universal locators, and flexible selector resolution to support multiple e-commerce websites. Tests cover:
- Homepage loading
- Product navigation
- Add-to-cart functionality

### 2. Backend API Testing (Mock API Client)
A simulated API client replicates realistic backend responses without requiring a live server. Supported behaviors:
- Retrieving product lists
- Fetching product details
- Adding products to a cart
- Checkout validation
- Processing assistant queries

DISCLAIMER: Running API test cases will fail due to a mock backend creation and not a real one.

### 3. LLM Assistant Testing
A controlled mock LLM implementation validates:
- Prevention of unsafe or harmful responses
- Avoidance of hallucinations
- Fallback responses for unknown queries

DISCLAIMER: Running LLM test cases will pass with a failsafe LLM in place.

## Installation

Install dependencies:

```
pip install -r requirements.txt
```

Install ChromeDriver (example for macOS):

```
brew install chromedriver
```

Set the testing URL in:

```
utils/config.py
```

## Running Tests

Run all tests:

```
pytest -v
```

Run a specific domain:

Frontend:
```
pytest tests/frontend -v
```

Backend:
```
pytest tests/backend -v
```

LLM:
```
pytest tests/llm -v
```

## Key Features

- Page Object Model architecture
- Universal locator system for multi-site compatibility
- Mock backend service for deterministic testing
- Mock LLM for behavioral validation
- Resilient element lookup utilities
- Clean pytest-based test organization

## Purpose

This framework is intended for educational and assessment purposes to demonstrate structured automation design, backend simulation, and assistant interaction testing.
