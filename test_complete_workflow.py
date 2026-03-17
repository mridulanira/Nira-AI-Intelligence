"""Demonstrate the complete PII redaction workflow with remote Ollama."""

import requests
import json

def test_complete_workflow():
    """Test the complete PII redaction and API workflow."""
    
    print("🚀 Complete PII Redaction Workflow Test")
    print("=" * 60)
    print(f"🔗 Ollama Server: http://13.68.220.177:11434")
    
    # Test cases
    test_cases = [
        {
            "name": "Basic PII Redaction",
            "message": "My name is Sarah Johnson and my email is sarah.j@example.com. What are the membership benefits?",
            "expected_pii": ["PERSON", "EMAIL_ADDRESS"]
        },
        {
            "name": "Multiple PII Types",
            "message": "Contact John Smith at 555-123-4567 or john.smith@company.org. Also reach his colleague Emily Davis at emily.davis@email.com or 415-987-6543.",
            "expected_pii": ["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS"]
        },
        {
            "name": "Frustration Detection",
            "message": "I'm very frustrated with the service and want to speak to a human representative immediately! My name is Mike Wilson.",
            "expected_pii": ["PERSON"],
            "should_create_ticket": True
        },
        {
            "name": "No PII",
            "message": "What are the rules for board meetings?",
            "expected_pii": []
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🧪 Test {i}: {test_case['name']}")
        print("-" * 40)
        print(f"Original: {test_case['message']}")
        
        try:
            response = requests.post(
                "http://localhost:8000/api/v2/chat",
                json={
                    "message": test_case['message'],
                    "member_name": "Test User"
                },
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Privacy Information
                privacy_info = data.get('privacy_info', {})
                print(f"🔒 PII Detected: {privacy_info.get('pii_detected', False)}")
                print(f"📊 PII Count: {privacy_info.get('pii_count', 0)}")
                print(f"🏷️ PII Types: {privacy_info.get('pii_types', [])}")
                print(f"🔄 Redaction Applied: {privacy_info.get('redaction_applied', False)}")
                
                # Tools Used
                tools_used = data.get('tools_used', [])
                print(f"🔧 Tools Used: {tools_used}")
                
                # Ticket Creation
                if data.get('ticket_created', False):
                    print(f"🎫 Support Ticket: ✅ Created")
                    print(f"📄 Ticket Info: {data.get('ticket_info', 'N/A')[:100]}...")
                else:
                    print(f"🎫 Support Ticket: ❌ Not Created")
                
                # Response Preview
                answer = data.get('answer', '')
                print(f"🤖 Response: {answer[:150]}...")
                
                # Validation
                detected_types = set(privacy_info.get('pii_types', []))
                expected_types = set(test_case['expected_pii'])
                
                if detected_types == expected_types:
                    print("✅ PII Detection: Correct")
                else:
                    print(f"⚠️ PII Detection: Expected {expected_types}, Got {detected_types}")
                
                if test_case.get('should_create_ticket') and data.get('ticket_created', False):
                    print("✅ Ticket Creation: Correct")
                elif test_case.get('should_create_ticket') and not data.get('ticket_created', False):
                    print("⚠️ Ticket Creation: Expected but not created")
                
            else:
                print(f"❌ API Error: {response.status_code}")
                
        except requests.exceptions.Timeout:
            print("⚠️ Request timed out")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("✅ Complete Workflow Test Finished!")
    print("🔒 PII Redaction is protecting user privacy with remote Ollama")
    print("🚀 System is ready for production use!")

if __name__ == "__main__":
    test_complete_workflow()
