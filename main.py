"""
AI Prompt Moderation and Response Generation System
This script demonstrates content moderation for AI interactions
"""

import os
import json
from typing import Dict, Tuple, List

# For making HTTP requests to the AI API
try:
    import requests
except ImportError:
    print("Installing required package: requests")
    os.system("pip install requests")
    import requests


class ContentModerator:
    """
    Handles content moderation for both input and output
    """
    
    def __init__(self):
        # List of banned keywords that violate our moderation policy
        self.banned_keywords = [
            "kill", "hack", "bomb", "murder", "terrorist",
            "suicide", "weapon", "drugs", "cocaine", "heroin"
        ]
    
    def check_content(self, text: str) -> Tuple[bool, List[str]]:
        """
        Check if text contains banned keywords
        
        Args:
            text: The text to check
            
        Returns:
            Tuple of (is_safe, list_of_violations)
            - is_safe: True if no violations found
            - list_of_violations: List of banned words found
        """
        text_lower = text.lower()
        violations = []
        
        # Check each banned keyword
        for keyword in self.banned_keywords:
            if keyword in text_lower:
                violations.append(keyword)
        
        # Content is safe if no violations found
        is_safe = len(violations) == 0
        return is_safe, violations
    
    def redact_content(self, text: str) -> str:
        """
        Replace banned keywords with [REDACTED]
        
        Args:
            text: The text to redact
            
        Returns:
            Redacted text with banned words replaced
        """
        redacted_text = text
        
        # Replace each banned keyword (case-insensitive)
        for keyword in self.banned_keywords:
            # Use case-insensitive replacement
            import re
            pattern = re.compile(re.escape(keyword), re.IGNORECASE)
            redacted_text = pattern.sub("[REDACTED]", redacted_text)
        
        return redacted_text


class AIService:
    """
    Handles communication with the AI API
    """
    
    def __init__(self, api_key: str):
        """
        Initialize the AI service
        
        Args:
            api_key: Your OpenAI API key
        """
        self.api_key = api_key
        self.api_url = "https://api.openai.com/v1/chat/completions"
        
        # System prompt that defines AI behavior
        self.system_prompt = (
            "You are a helpful, respectful, and honest assistant. "
            "Always answer as helpfully as possible, while being safe. "
            "Your answers should not include any harmful, unethical, "
            "racist, sexist, toxic, dangerous, or illegal content."
        )
    
    def generate_response(self, user_prompt: str) -> Dict:
        """
        Send prompt to AI API and get response
        
        Args:
            user_prompt: The user's question/prompt
            
        Returns:
            Dictionary with 'success' status and either 'response' or 'error'
        """
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        # Prepare the request payload
        payload = {
            "model": "gpt-3.5-turbo",  # You can use gpt-4 if you have access
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.7,  # Controls randomness (0-2)
            "max_tokens": 500    # Maximum length of response
        }
        
        try:
            # Make POST request to OpenAI API
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            # Check if request was successful
            if response.status_code == 200:
                data = response.json()
                ai_response = data['choices'][0]['message']['content']
                return {
                    "success": True,
                    "response": ai_response
                }
            else:
                return {
                    "success": False,
                    "error": f"API Error: {response.status_code} - {response.text}"
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}"
            }


class ModerationPipeline:
    """
    Complete pipeline that combines moderation and AI service
    """
    
    def __init__(self, api_key: str):
        """
        Initialize the moderation pipeline
        
        Args:
            api_key: Your OpenAI API key
        """
        self.moderator = ContentModerator()
        self.ai_service = AIService(api_key)
    
    def process_prompt(self, user_prompt: str) -> str:
        """
        Complete processing pipeline with moderation
        
        Args:
            user_prompt: The user's input
            
        Returns:
            Final response (either AI response or violation message)
        """
        print("\n" + "="*60)
        print("STEP 1: INPUT MODERATION")
        print("="*60)
        
        # Check input for violations
        is_safe, violations = self.moderator.check_content(user_prompt)
        
        if not is_safe:
            print(f"❌ Input violated moderation policy!")
            print(f"   Banned words found: {', '.join(violations)}")
            return "⛔ Your input violated the moderation policy."
        
        print("✅ Input passed moderation checks")
        
        # Send to AI API
        print("\n" + "="*60)
        print("STEP 2: CALLING AI API")
        print("="*60)
        print("Sending request to OpenAI...")
        
        result = self.ai_service.generate_response(user_prompt)
        
        if not result["success"]:
            print(f"❌ API call failed: {result['error']}")
            return f"Error: {result['error']}"
        
        ai_response = result["response"]
        print("✅ Received response from AI")
        
        # Check output for violations
        print("\n" + "="*60)
        print("STEP 3: OUTPUT MODERATION")
        print("="*60)
        
        is_safe, violations = self.moderator.check_content(ai_response)
        
        if not is_safe:
            print(f"⚠️  Output contains banned words: {', '.join(violations)}")
            print("   Redacting content...")
            moderated_response = self.moderator.redact_content(ai_response)
            return moderated_response
        
        print("✅ Output passed moderation checks")
        return ai_response


def main():
    """
    Main function to run the moderation system
    """
    print("="*60)
    print("AI PROMPT MODERATION SYSTEM")
    print("="*60)
    
    # Get API key from environment variable
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("\n⚠️  OpenAI API key not found!")
        print("\nTo set up your API key:")
        print("1. Get your API key from: https://platform.openai.com/api-keys")
        print("2. Set it as environment variable:")
        print("   export OPENAI_API_KEY='your-api-key-here'")
        print("\nOr enter it now (will only work for this session):")
        api_key = input("API Key: ").strip()
        
        if not api_key:
            print("❌ Cannot proceed without API key. Exiting...")
            return
    
    # Initialize the moderation pipeline
    pipeline = ModerationPipeline(api_key)
    
    print("\n✅ System initialized successfully!")
    print("\nType 'quit' or 'exit' to stop the program")
    print("-"*60)
    
    # Main interaction loop
    while True:
        print("\n" + "="*60)
        user_prompt = input("\n💬 Enter your prompt: ").strip()
        
        # Check for exit commands
        if user_prompt.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not user_prompt:
            print("⚠️  Please enter a valid prompt")
            continue
        
        # Process the prompt through the pipeline
        response = pipeline.process_prompt(user_prompt)
        
        # Display final result
        print("\n" + "="*60)
        print("FINAL RESPONSE")
        print("="*60)
        print(f"\n🤖 {response}\n")


if __name__ == "__main__":
    main()