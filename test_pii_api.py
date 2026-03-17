"""Test the complete PII redaction API integration."""

import requests
import json

def test_pii_api():
    """Test PII redaction through the API endpoint."""
    
    print("🔒 Testing PII Redaction API")
    print("=" * 50)
    
    # Test message with PII
    test_message = "My name is John Smith and my phone number is 555-123-4567. Please email me at john.smith@example.com with the membership benefits."
    
    print(f"Original message: {test_message}")
    
    try:
        response = requests.post(
            "http://localhost:8000/api/v2/chat",
            json={
                "message": test_message,
                "member_name": "Test User"
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            
            print("\n✅ API Response Successful!")
            print(f"Answer: {data.get('answer', 'No answer')[:200]}...")
            
            # Check privacy information
            privacy_info = data.get('privacy_info', {})
            print(f"\n🔒 Privacy Protection:")
            print(f"  PII Detected: {privacy_info.get('pii_detected', False)}")
            print(f"  PII Count: {privacy_info.get('pii_count', 0)}")
            print(f"  PII Types: {privacy_info.get('pii_types', [])}")
            print(f"  Redaction Applied: {privacy_info.get('redaction_applied', False)}")
            print(f"  Privacy Valid: {privacy_info.get('privacy_valid', True)}")
            
            # Check tools used
            tools_used = data.get('tools_used', [])
            print(f"\n🔧 Tools Used: {tools_used}")
            
            # Check if ticket was created
            if data.get('ticket_created', False):
                print(f"🎫 Support Ticket Created: {data.get('ticket_info', 'N/A')}")
            
            print("\n✅ PII Redaction API Test Complete!")
            
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.Timeout:
        print("⚠️ Request timed out - this might be expected if Ollama is not running")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - make sure the FastAPI server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    test_pii_api()
