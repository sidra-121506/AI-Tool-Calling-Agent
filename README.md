# AI Tool-Calling Shopping Agent

## 1. Project Overview

The AI Tool-Calling Shopping Agent is a Python-based application powered by Google's Gemini API.

It demonstrates how an AI model understands a user's question, identifies the appropriate Python function, executes it, and returns the result in natural language.

The application retrieves product prices from a local JSON database using AI-powered function calling.

## 2. Project Objective

The main objective is to demonstrate AI-powered function calling by integrating a Gemini model with custom Python functions and a local product database.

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
- Git and GitHub

## 4. Project Features

- AI-powered natural language understanding
- Automatic function calling using Gemini
- Product price lookup
- Local JSON database integration
- Natural language AI responses
- Product search with partial name matching
- Handling of missing and multiple product matches
- Secure API key configuration using environment variables

## 5. Project Structure

```text
AI-Tool-Calling-Agent/
│
├── main.py
├── tools.py
├── product.json
├── requirements.txt
├── test_tool.py
├── README.md
└── .gitignore
```

Note: The `.env` file is created locally to store the Gemini API key and is excluded from GitHub using `.gitignore`.

## 6. Available Tool

### get_product_price(product_name: str) -> dict

This custom Python function retrieves product information from `product.json`.

Its responsibilities include:

- Reading product information from the JSON database.
- Searching for products using partial or full product names.
- Returning the matching product name, price, and currency.
- Returning an error if the requested product does not exist.
- Asking for a more specific name when multiple products match.

Example tool result:

```json
{
    "name": "iPhone 15",
    "price": 250000,
    "currency": "PKR"
}
```

## 7. Actual AI Tool-Calling Loop

The application uses the Google Gen AI SDK to implement automatic function calling.

The actual implementation is divided into the following steps:

### Step 1: Initialize the Environment

The application loads the Gemini API key from the `.env` file using `python-dotenv`.

```python
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
```

### Step 2: Initialize Gemini Client

The Google Gen AI SDK creates a client using the API key.

```python
client = genai.Client(api_key=api_key)
```

### Step 3: Register the Python Tool

The application creates a Gemini chat session and provides the custom Python function through the tools configuration.

```python
chat = client.chats.create(
    model=MODEL,
    config={
        "tools": [get_product_price]
    }
)
```

This makes the Python function available to Gemini for automatic function calling.

### Step 4: Send User Query

The user's natural language question is sent to Gemini.

```python
response = chat.send_message(question)
```

### Step 5: AI Tool Selection

Gemini analyzes the user's question and determines whether the registered Python function is required.

For example:

"What is the price of iPhone 15?"

Gemini identifies that product price information is needed and selects `get_product_price()`.

### Step 6: Automatic Function Execution

The Google Gen AI SDK handles the function call automatically.

It passes the product name identified by Gemini to the Python function.

```python
get_product_price(product_name)
```

### Step 7: Database Access and Tool Result

The Python function reads `product.json`, searches for the requested product, and returns the matching information.

The SDK handles returning the function result to Gemini.

### Step 8: Final AI Response

Gemini uses the returned tool result to generate a natural language response.

The application displays the final response using:

```python
return response.text
```

**Overall Workflow:**

```text
User Question
      |
      v
Gemini API
      |
      v
AI Understands the Query
      |
      v
Selects get_product_price()
      |
      v
Google Gen AI SDK
      |
      v
Executes Python Function
      |
      v
Reads product.json
      |
      v
Returns Product Information
      |
      v
Gemini Generates Final Response
      |
      v
Displays Answer to User
```

## 8. Example Execution

**User Input:**

```text
What is the price of iPhone 15?
```

**Tool Called:**

```text
get_product_price
```

**Tool Result:**

```json
{
    "name": "iPhone 15",
    "price": 250000,
    "currency": "PKR"
}
```

**Agent Response:**

```text
The price of the iPhone 15 is PKR 250,000.
```

## 9. Installation and Setup

### Step 1: Install Python

Install Python on your computer.

### Step 2: Clone the Repository

```bash
git clone https://github.com/sidra-121506/AI-Tool-Calling-Agent.git
```

Navigate to the project directory:

```bash
cd AI-Tool-Calling-Agent
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

### Step 5: Run the Application

```bash
python main.py
```

## 10. Requirements

- Python
- Google Gemini API access
- Internet connection
- Valid Gemini API key
- Required Python dependencies

## 11. Security

The Gemini API key is stored in an environment variable using the `.env` file.

The `.env` file is excluded from version control through `.gitignore` to prevent accidental exposure of sensitive credentials.

## 12. Learning Outcomes

Through this project, the following concepts were implemented:

- AI function calling
- Automatic tool execution
- Python function integration
- Gemini API integration
- Local JSON data handling
- Natural language processing through an AI model
- Environment variable management
- Git and GitHub version control

## 13. Future Improvements

- Add more product-related tools.
- Implement conversation memory.
- Improve product search functionality.
- Add product comparison.
- Develop a graphical user interface.

## 14. Project Status

**Core AI tool-calling functionality implemented and tested successfully.**

The project demonstrates how a Gemini model can select and execute a custom Python function through the Google Gen AI SDK to retrieve product information from a local JSON database.