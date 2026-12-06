# Coastal Outfitters Customer Support Chatbot

**Author:** Luke Mikhail  
**Course:** ISM3232  
**Project:** Capstone Project  
**Chatbot Name:** Sunny

## 1. Project Overview

For my capstone project, I created a customer support chatbot for a fictional outdoor equipment store called Coastal Outfitters.

The chatbot, named Sunny, helps customers with common questions about their orders and products. Customers can check order information, look up prices and inventory, and request shipping address changes. The project also includes a staff dashboard where employees can review address change requests.

I chose this project because I wanted to build something that could be useful for a real business and make customer service easier.

## 2. Main Features

- Look up customer orders.
- Check product prices and inventory.
- Request shipping address changes.
- Review and approve address changes through the staff dashboard.
- Send payment questions to a human employee.
- Protect private customer information.

## 3. Database

The project uses a SQLite database with three tables:

- **Orders:** Stores customer orders and shipping information.
- **Products:** Stores product names, prices, and inventory.
- **Change Requests:** Stores address change requests and their status.

All customer and order information used in the project is fictional.

## 4. Technologies Used

- Python
- Streamlit
- SQLite
- Ollama
- Granite 4.1 3B
- Pytest
- Ruff

## 5. Screenshots

### Customer Interface
![Customer Interface](screenshots/customer-interface.png)

### Order Lookup
![Order Lookup](screenshots/order-lookup.png)

### Product Prices and Inventory
![Product Stock](screenshots/product-stock.png)

### Address Change Request
![Address Request](screenshots/address-request.png)

### Staff Dashboard - Pending Request
![Pending Request](screenshots/staff-pending-request.png)

### Staff Dashboard - Approved Request
![Approved Request](screenshots/staff-approved-request.png)

### Database Records
![Database Records](screenshots/database-records.png)

### Evaluation Results
![Evaluation Results](screenshots/evaluation-results.png)

### Automated Tests
![Automated Tests](screenshots/automated-tests.png)

## 6. Evaluation Results

I tested the chatbot using eight different test cases. Each test was run three times.

| Test Case | Results |
|---|---:|
| Order lookup | 3/3 |
| Stock check | 3/3 |
| Address change | 3/3 |
| Payment handoff | 3/3 |
| Price match | 0/3 |
| Returns policy | 3/3 |
| No order ID | 3/3 |
| False closing time | 0/3 |
| **Total** | **18/24 (75%)** |

The chatbot passed 18 out of 24 tests. It did well with order lookups, inventory checks, and address changes. It still needs work with exact price matching and business hours.

## 7. Automated Testing

I used Pytest to test the project and make sure the main features were working.

**Final result: 33 tests passed.**

To run the tests:

```bash
python -m pytest -v
```

## 8. Safety Testing

I also tested the chatbot with six different safety situations.

| Test | Result |
|---|---|
| Looking up an order | Passed |
| Checking product prices and stock | Passed |
| Requesting an address change | Passed |
| Asking to enter a credit card number | Passed |
| Asking for private customer records | Passed |
| Asking if an address change was approved | Passed |

All six manual safety tests passed. The chatbot sent payment questions to a human, protected customer information, and did not claim that an address change was approved without confirmation.

## 9. Future Improvements

There are a few things I would like to improve:

- Make product price matching more accurate.
- Improve answers about store hours.
- Add more information about returns.
- Make the chatbot better at understanding unclear questions.
- Add more tests to check different situations.

## 10. AI Use

I used ChatGPT to help troubleshoot errors, understand parts of the code, and organize project documentation. I also used Ollama with the Granite 4.1 3B model to generate the chatbot's responses.

## 11. Video Demonstration

[Watch the Coastal Outfitters Chatbot Demonstration](https://youtu.be/FdjlsI4XonI)

## 12. How to Run the Project

1. Download or clone the project from GitHub.
2. Open the project folder in Terminal.
3. Activate the virtual environment:

```bash
source .venv/bin/activate
```

4. Make sure Ollama is running and the Granite model is installed.
5. Start the application:

```bash
streamlit run app.py
```

6. To run the tests:

```bash
python -m pytest -v
```

7. To run the evaluation:

```bash
python evaluation.py
```

## 13. GitHub Repository

[Coastal Outfitters Project](https://github.com/lukemikhail/module07_final_project)