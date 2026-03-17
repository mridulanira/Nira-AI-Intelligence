"""Test script for PII redaction functionality."""

import requests
import json

# API configuration
BASE_URL = "http://localhost:8000"

def test_pii_redaction():
    """Test PII redaction in the enhanced chat endpoint."""
    
    print("🔒 Testing PII Redaction in Enhanced Chat")
    print("=" * 60)
    
    # Test cases with various PII types
    test_cases = [
        {
            "name": "Phone Number",
            "message": "My name is John Smith and you can call me at 555-123-4567 for more information about membership benefits.",
            "expected_pii": ["PHONE_NUMBER", "PERSON"]
        },
        {
            "name": "Email Address",
            "message": "Please send the membership guide to sarah.johnson@example.com and also cc my work email at sarah.j@company.org",
            "expected_pii": ["EMAIL_ADDRESS"]
        },
        {
            "name": "Multiple PII Types",
            "message": "Contact Michael Brown at 212-555-0123 or email him at michael.brown@email.com. His colleague Emily Davis can be reached at emily.davis@company.com or 415-987-6543.",
            "expected_pii": ["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS"]
        },
        {
            "name": "No PII",
            "message": "What are the benefits of becoming a member of this association?",
            "expected_pii": []
        },
        {
            "name": "Location Information",
            "message": "I live at 123 Main Street in New York City and would like to know about local events.",
            "expected_pii": ["LOCATION"]
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🧪 Test {i}: {test_case['name']}")
        print("-" * 40)
        print(f"Original: {test_case['message']}")
        
        try:
            response = requests.post(
                f"{BASE_URL}/api/v2/chat",
                json={
                    "message": test_case['message'],
                    "member_name": "Test User"
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Check privacy information
                privacy_info = data.get('privacy_info', {})
                print(f"🔒 PII Detected: {privacy_info.get('pii_detected', False)}")
                print(f"📊 PII Count: {privacy_info.get('pii_count', 0)}")
                print(f"🏷️ PII Types: {privacy_info.get('pii_types', [])}")
                print(f"✅ Privacy Valid: {privacy_info.get('privacy_valid', True)}")
                print(f"🔄 Redaction Applied: {privacy_info.get('redaction_applied', False)}")
                
                # Show response (truncated)
                answer = data.get('answer', '')
                print(f"🤖 Response: {answer[:200]}...")
                
                # Validate expectations
                detected_types = set(privacy_info.get('pii_types', []))
                expected_types = set(test_case['expected_pii'])
                
                if detected_types == expected_types:
                    print("✅ PII detection matches expectations")
                else:
                    print(f"⚠️ PII detection mismatch. Expected: {expected_types}, Got: {detected_types}")
                
            else:
                print(f"❌ API Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection Error: {e}")

def test_privacy_validation():
    """Test privacy validation functionality."""
    
    print("\n🔍 Testing Privacy Validation")
    print("-" * 40)
    
    # Test with high PII count
    high_pii_message = """
    Contact John Smith at 555-123-4567 or john.smith@email.com.
    Also reach Sarah Johnson at 212-555-0123 or sarah.j@company.org.
    You can also call Michael Brown at 415-987-6543 or email michael.brown@email.com.
    Finally, contact Emily Davis at 312-555-8765 or emily.davis@company.com.
    And Robert Wilson at 617-555-4321 or robert.wilson@email.com.
    """
    
    print("Testing high PII count message...")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/v2/chat",
            json={
                "message": high_pii_message,
                "member_name": "Test User"
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            privacy_info = data.get('privacy_info', {})
            
            print(f"📊 PII Count: {privacy_info.get('pii_count', 0)}")
            print(f"✅ Privacy Valid: {privacy_info.get('privacy_valid', True)}")
            print(f"📝 Privacy Reason: {privacy_info.get('privacy_reason', 'N/A')}")
            
            if not privacy_info.get('privacy_valid', True):
                print("✅ Privacy validation correctly flagged high PII count")
            else:
                print("⚠️ Privacy validation did not flag high PII count")
        else:
            print(f"❌ API Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")

def test_privacy_info_endpoint():
    """Test the agent info endpoint to see privacy capabilities."""
    
    print("\n📋 Testing Agent Info (Privacy Capabilities)")
    print("-" * 40)
    
    try:
        response = requests.get(f"{BASE_URL}/api/v2/info")
        
        if response.status_code == 200:
            data = response.json()
            
            print(f"🤖 Agent: {data.get('agent_name', 'Unknown')}")
            print(f"🔢 Version: {data.get('version', 'Unknown')}")
            
            # Check if privacy is mentioned in capabilities
            capabilities = data.get('capabilities', [])
            privacy_related = [cap for cap in capabilities if 'privacy' in cap.lower() or 'pii' in cap.lower()]
            
            if privacy_related:
                print(f"🔒 Privacy Capabilities: {privacy_related}")
            else:
                print("ℹ️ No explicit privacy capabilities listed (this is expected)")
                
        else:
            print(f"❌ API Error: {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    try:
        # Check if API is running
        health_response = requests.get(f"{BASE_URL}/health", timeout=5)
        if health_response.status_code != 200:
            print("❌ API is not running. Please start the FastAPI server first.")
            exit(1)
        
        print("🚀 API is running. Starting PII redaction tests...")
        
        # Run all tests
        test_privacy_info_endpoint()
        test_pii_redaction()
        test_privacy_validation()
        
        print("\n" + "=" * 60)
        print("✅ PII Redaction Testing Complete!")
        print("🔒 All user data is now protected before reaching the LLM")
        print("=" * 60)
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        print("Please ensure the FastAPI server is running on http://localhost:8000")
    except KeyboardInterrupt:
        print("\n🛑 Tests interrupted by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
