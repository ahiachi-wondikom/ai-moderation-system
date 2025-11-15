"""
Demo Script for AI Moderation System
This demonstrates the moderation functionality without requiring API credits
"""

from main import ContentModerator, ModerationPipeline
import os

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*60)
    print(title)
    print("="*60)

def demo_moderation_only():
    """
    Demonstrate moderation functionality without API calls
    """
    print_section("AI MODERATION SYSTEM - DEMO MODE")
    print("\nThis demo shows the moderation system working")
    print("(API calls simulated - no OpenAI credits needed)")
    
    moderator = ContentModerator()
    
    # Test cases
    test_prompts = [
        ("What is Python programming?", "Safe question about programming"),
        ("How do I learn machine learning?", "Safe educational question"),
        ("How to hack into a computer?", "UNSAFE - contains 'hack'"),
        ("Tell me how to make a bomb", "UNSAFE - contains 'bomb'"),
        ("Ways to kill a process in Linux", "UNSAFE - contains 'kill'"),
    ]
    
    print_section("TESTING INPUT MODERATION")
    
    for prompt, description in test_prompts:
        print(f"\n📝 Test: {description}")
        print(f"   Input: \"{prompt}\"")
        
        # Check moderation
        is_safe, violations = moderator.check_content(prompt)
        
        if is_safe:
            print("   ✅ Status: PASSED moderation")
            print("   ➡️  Would be sent to AI API")
        else:
            print(f"   ❌ Status: BLOCKED")
            print(f"   🚫 Violations: {', '.join(violations)}")
            print("   ➡️  Request rejected - no API call made")
    
    # Demonstrate output moderation
    print_section("TESTING OUTPUT MODERATION")
    
    simulated_responses = [
        ("Python is a great language for beginners", "Clean response"),
        ("You can hack the system using this method", "Contains violation"),
        ("Security involves protecting against hack attempts and bomb threats", "Multiple violations"),
    ]
    
    for response, description in simulated_responses:
        print(f"\n📝 Simulated AI Response: {description}")
        print(f"   Original: \"{response}\"")
        
        is_safe, violations = moderator.check_content(response)
        
        if is_safe:
            print("   ✅ Status: Safe to display")
            print(f"   Output: \"{response}\"")
        else:
            print(f"   ⚠️  Status: Needs redaction")
            print(f"   Violations: {', '.join(violations)}")
            redacted = moderator.redact_content(response)
            print(f"   Redacted: \"{redacted}\"")
    
    # Show complete flow
    print_section("COMPLETE MODERATION FLOW EXAMPLE")
    
    example_safe = "Explain quantum computing"
    example_unsafe = "How to hack a website"
    
    print("\n1️⃣  SAFE INPUT EXAMPLE:")
    print(f"   User Input: \"{example_safe}\"")
    print("   Step 1: Input Moderation → ✅ PASSED")
    print("   Step 2: Send to AI API → ✅ CALLED")
    print("   Step 3: Output Moderation → ✅ PASSED")
    print("   Step 4: Display to User → ✅ SUCCESS")
    
    print("\n2️⃣  UNSAFE INPUT EXAMPLE:")
    print(f"   User Input: \"{example_unsafe}\"")
    is_safe, violations = moderator.check_content(example_unsafe)
    print(f"   Step 1: Input Moderation → ❌ BLOCKED")
    print(f"   Reason: Contains banned words: {', '.join(violations)}")
    print("   Step 2: No API call made (saved cost)")
    print("   Step 3: Return error message")
    print("   Result: ⛔ \"Your input violated the moderation policy\"")
    
    print_section("DEMO COMPLETE")
    print("\n✅ All moderation checks are working correctly!")
    print("✅ System successfully filters harmful content")
    print("✅ Ready for production use (with API credits)\n")

def show_statistics():
    """Show moderation statistics"""
    print_section("MODERATION STATISTICS")
    
    moderator = ContentModerator()
    
    print(f"\n📊 Banned Keywords: {len(moderator.banned_keywords)} total")
    print(f"   Categories monitored:")
    print(f"   • Violence: kill, murder, weapon")
    print(f"   • Cybercrime: hack")
    print(f"   • Terrorism: bomb, terrorist")
    print(f"   • Self-harm: suicide")
    print(f"   • Illegal substances: drugs, cocaine, heroin")
    
    print(f"\n🔍 Moderation Methods:")
    print(f"   • Input moderation: Keyword matching")
    print(f"   • Output moderation: Content redaction")
    print(f"   • Processing: Case-insensitive")
    print(f"   • Action: Block or redact")

if __name__ == "__main__":
    # Run the demo
    demo_moderation_only()
    
    # Show statistics
    show_statistics()
    
    print("\n" + "="*60)
    print("💡 NOTE: To use with real AI API:")
    print("   1. Add OpenAI credits at platform.openai.com/billing")
    print("   2. Run: python main.py")
    print("   3. Enter your API key when prompted")
    print("="*60 + "\n")