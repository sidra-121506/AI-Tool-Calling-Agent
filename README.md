# AI Tool-Calling Shopping Agent

## 1. Project Overview

The AI Tool-Calling Shopping Agent is a Python-based application powered by Google's Gemini API.

It demonstrates how an AI model can understand a user's question, select an appropriate Python function, execute that function, and return the result in natural language.

The application retrieves product prices from a local JSON database.

## 2. Project Objective

The main objective is to demonstrate AI-powered function calling using a local product database.

For example, when a user asks:

"What is the price of iPhone 15?"

Gemini identifies that product price information is required and calls the `get_product_price()` Python function.

## 3. Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- JSON
- python-dotenv
- Visual Studio Code

## 4. Project Features

- AI-powered natural language understanding
- Automatic function calling
- Product price lookup
- Local JSON database integration
- Natural language responses
- Secure API key configuration using environment variables

## 5. Project Structure

```text
AI-Tool-Calling-Agent/
│
├── main.py
├── tools.py
├── product.json
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 6. Available Tool

### get_product_price(product_name)

This Python function:

1. Reads product information from `product.json`.
2. Searches for the requested product.
3. Retrieves its price.
4. Returns the product name, price, and currency.
5. Returns an error if the product does not exist.

## 7. AI Tool-Calling Loop

The application follows these steps:

**Step 1: User Input**

The user enters a question, such as:

"What is the price of iPhone 15?"

**Step 2: Send Request to Gemini**

The user's question is sent to the Gemini model through the Google Gen AI SDK.

**Step 3: Tool Selection**

Gemini analyzes the question and decides whether the `get_product_price` function is required.

**Step 4: Function Execution**

The SDK automatically executes the selected Python function with the product name provided by Gemini.

**Step 5: Database Access**

The function reads `product.json` and retrieves the matching product information.

**Step 6: Return Tool Result**

The function returns the product name and price to the AI model.

**Step 7: Final AI Response**

Gemini generates a natural language response and displays it to the user.

## 8. Example Execution

User Input:

"What is the price of iPhone 15?"

Tool Execution:

`get_product_price`

Tool Result:

```json
{
    "name": "iPhone 15",
    "price": 250000,
    "currency": "PKR"
}
```

Agent Response:

"The price of the iPhone 15 is PKR 250,000."

## 9. Installation and Setup

### Step 1: Install Python

Install Python on your computer.

### Step 2: Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key

Create a `.env` file in the project directory.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

### Step 4: Run the Application

```bash
python main.py
```

## 10. Requirements

The project requires:

- Python
- Google Gemini API access
- Internet connection
- A valid Gemini API key

## 11. Security

The API key is stored in an environment variable using the `.env` file.

The `.env` file is excluded from version control through `.gitignore`.

## 12. Learning Outcomes

Through this project, the following concepts were implemented:

- AI function calling
- Python function integration
- Local JSON data handling
- API integration
- Environment variable management
- AI-assisted application development

## 13. Future Improvements

- Add more product-related tools.
- Implement conversation memory.
- Improve product search.
- Add product comparison.
- Develop a graphical user interface.

## 14. Project Status

Core AI tool-calling functionality implemented and tested successfully.

The project demonstrates an AI model selecting and executing a Python function to retrieve product information from a local JSON database.