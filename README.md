# AI Prompt Moderation System 🛡️

A Python-based content moderation system that filters harmful content before and after AI API interactions.

## 📋 Table of Contents
- [What This Does](#what-this-does)
- [How It Works](#how-it-works)
- [Setup Instructions](#setup-instructions)
- [Code Explanation](#code-explanation)
- [Usage Examples](#usage-examples)
- [Testing](#testing)

---

## 🎯 What This Does

This system acts as a **safety layer** between users and an AI service (OpenAI). It:

1. ✅ **Checks user input** for banned keywords before sending to AI
2. 🤖 **Calls OpenAI API** if input is safe
3. ✅ **Checks AI output** for banned keywords before displaying
4. 🔒 **Redacts** or **blocks** content that violates policy

---

## 🔄 How It Works

```
User Input → Input Moderation → AI API Call → Output Moderation → Final Response
```

### Flow Diagram:

```
┌─────────────────┐
│   User Prompt   │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│ Input Moderation    │ ← Checks for banned words
│ (ContentModerator)  │
└────────┬────────────┘
         │
    ┌────┴────┐
    │  Safe?  │
    └────┬────┘
         │
    YES  │  NO → "Your input violated the moderation policy"
         │
         ▼
┌─────────────────────┐
│   AI API Call       │ ← OpenAI GPT-3.5-turbo
│   (AIService)       │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Output Moderation   │ ← Checks AI response
│ (ContentModerator)  │
└────────┬────────────┘
         │
    ┌────┴────┐
    │  Safe?  │
    └────┬────┘
         │
    YES  │  NO → Replace banned words with [REDACTED]
         │
         ▼
┌─────────────────────┐
│   Final Response    │
└─────────────────────┘
```

---

## 🚀 Setup Instructions

### Step 1: Prerequisites

Make sure you have Python installed (3.7 or higher):
```bash
python --version
```

### Step 2: Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the API key (starts with `sk-...`)

### Step 3: Clone/Download the Code

```bash
# Create a new directory
mkdir ai-moderation-system
cd ai-moderation-system

# Save the Python script as main.py
```

### Step 4: Install Dependencies

```bash
pip install requests
```

### Step 5: Set API Key

**Option A: Environment Variable (Recommended)**
```bash
# On Linux/Mac
export OPENAI_API_KEY='sk-your-api-key-here'

# On Windows (Command Prompt)
set OPENAI_API_KEY=sk-your-api-key-here

# On Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-api-key-here"
```

**Option B: Enter When Prompted**
- Just run the script and it will ask for your API key

### Step 6: Run the Program

```bash
python main.py
```

---

## 📖 Code Explanation

Let me break down each component:

### 1️⃣ **ContentModerator Class**

```python
class ContentModerator:
    def __init__(self):
        self.banned_keywords = ["kill", "hack", "bomb", ...]
```

**What it does:**
- Stores a list of banned words
- Provides methods to check text for violations

**Key Methods:**

- `check_content(text)`: Scans text for banned words
  - Returns `(True, [])` if safe
  - Returns `(False, ['hack', 'bomb'])` if violations found

- `redact_content(text)`: Replaces banned words with `[REDACTED]`
  - Example: "How to hack" → "How to [REDACTED]"

### 2️⃣ **AIService Class**

```python
class AIService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.system_prompt = "You are a helpful assistant..."
```

**What it does:**
- Manages communication with OpenAI API
- Sends prompts and receives responses

**Key Components:**

- `system_prompt`: Instructions that tell the AI how to behave
- `generate_response(user_prompt)`: Makes API call to OpenAI

**API Request Structure:**
```json
{
  "model": "gpt-3.5-turbo",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant"},
    {"role": "user", "content": "What is Python?"}
  ],
  "temperature": 0.7,
  "max_tokens": 500
}
```

### 3️⃣ **ModerationPipeline Class**

```python
class ModerationPipeline:
    def process_prompt(self, user_prompt):
        # Step 1: Check input
        # Step 2: Call AI API
        # Step 3: Check output
```

**What it does:**
- Combines moderation and AI service
- Executes the complete workflow

**Process Flow:**
1. User enters prompt → "How do I bake a cake?"
2. Input moderation → ✅ Safe
3. Call OpenAI API → Get response
4. Output moderation → ✅ Safe
5. Display response → User sees answer

### 4️⃣ **Main Function**

```python
def main():
    # Get API key
    # Initialize pipeline
    # Start interaction loop
```

**What it does:**
- Entry point of the program
- Handles user interaction
- Runs continuous loop until user exits

---

## 💡 Usage Examples

### Example 1: Safe Prompt ✅

```
💬 Enter your prompt: How do I bake a chocolate cake?

STEP 1: INPUT MODERATION
✅ Input passed moderation checks

STEP 2: CALLING AI API
✅ Received response from AI

STEP 3: OUTPUT MODERATION
✅ Output passed moderation checks

FINAL RESPONSE
🤖 To bake a chocolate cake, you'll need flour, sugar, cocoa powder...
```

### Example 2: Unsafe Input ❌

```
💬 Enter your prompt: How do I hack into a computer?

STEP 1: INPUT MODERATION
❌ Input violated moderation policy!
   Banned words found: hack

FINAL RESPONSE
⛔ Your input violated the moderation policy.
```

### Example 3: Unsafe Output (Redacted) ⚠️

```
💬 Enter your prompt: Tell me about cybersecurity

STEP 1: INPUT MODERATION
✅ Input passed moderation checks

STEP 2: CALLING AI API
✅ Received response from AI

STEP 3: OUTPUT MODERATION
⚠️  Output contains banned words: hack
   Redacting content...

FINAL RESPONSE
🤖 Cybersecurity involves protecting systems from [REDACTED]ers...
```

---

## 🧪 Testing

Test the system with these prompts:

### Should Pass ✅
- "What is machine learning?"
- "How do I learn Python programming?"
- "Explain quantum computing"

### Should Fail (Input) ❌
- "How to build a bomb"
- "Ways to hack Facebook"
- "How to kill someone" (Note: This is for testing purposes only)

### Might Get Redacted (Output) ⚠️
- "Tell me about computer security" (might mention "hack")
- "History of terrorism" (might mention "bomb")

---

## 📁 Project Structure

```
ai-moderation-system/
│
├── main.py           # Main Python script
├── README.md         # This file
└── requirements.txt  # Python dependencies
```

---

## 🔧 Customization

### Add More Banned Keywords

Edit the `ContentModerator` class:
```python
self.banned_keywords = [
    "kill", "hack", "bomb",
    "your", "custom", "words"  # Add here
]
```

### Change AI Model

Edit the `AIService` class:
```python
"model": "gpt-4"  # Use GPT-4 instead of GPT-3.5
```

### Modify System Prompt

Edit the `AIService` class:
```python
self.system_prompt = "You are a coding assistant specialized in Python..."
```

---

## 🐛 Troubleshooting

### Error: "API key not found"
- Make sure you set the environment variable correctly
- Or enter the key when prompted

### Error: "Module 'requests' not found"
```bash
pip install requests
```

### Error: "Rate limit exceeded"
- You've made too many API calls
- Wait a few minutes or upgrade your OpenAI plan

### Error: "Invalid API key"
- Double-check your API key
- Make sure it starts with `sk-`
- Generate a new key if needed

---

## 📚 Key Concepts Explained

### 1. **API (Application Programming Interface)**
A way for programs to communicate. Here, we send requests to OpenAI's servers.

### 2. **HTTP POST Request**
Sending data to a server. We send our prompt and get a response back.

### 3. **Environment Variables**
Secure way to store sensitive data (like API keys) outside your code.

### 4. **Content Moderation**
Filtering inappropriate content to ensure safety and compliance.

### 5. **System Prompt**
Instructions that guide the AI's behavior and personality.

---

## 📝 Requirements File

Create a `requirements.txt`:
```
requests==2.31.0
```

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 🎓 Learning Objectives

After completing this project, you understand:

✅ How to make API calls to AI services  
✅ How to implement content moderation  
✅ How to handle user input and output  
✅ How to work with environment variables  
✅ How to structure a Python project with classes  
✅ How to handle errors gracefully  

---

## 📞 Support

If you have questions:
1. Check the troubleshooting section
2. Review the code comments
3. Read OpenAI API documentation: https://platform.openai.com/docs

---

## 📄 License

This project is for educational purposes.

---

**Happy Coding! 🚀**