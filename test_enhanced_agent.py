"""Test script for the enhanced AssociationBrain Agent."""

import requests
import json
import time

# API configuration
BASE_URL = "http://localhost:8000"

def test_enhanced_chat():
    """Test the enhanced chat endpoint with various scenarios."""
    
    print("🧪 Testing Enhanced AssociationBrain Agent")
    print("=" * 50)
    
    # Test 1: Policy Search (should use search_association_policies tool)
    print("\n📋 Test 1: Policy Search")
    print("-" * 30)
    
    response = requests.post(
        f"{BASE_URL}/api/v2/chat",
        json={
            "message": "What are the benefits of membership?",
            "member_name": "John Smith"
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['answer'][:200]}...")
        print(f"🔧 Tools Used: {data['tools_used']}")
        print(f"📚 Sources: {len(data['sources'])} found")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
    
    # Test 2: Frustration Detection (should create support ticket)
    print("\n🎫 Test 2: Frustration Detection & Ticket Creation")
    print("-" * 30)
    
    response = requests.post(
        f"{BASE_URL}/api/v2/chat",
        json={
            "message": "I'm very frustrated with the service and want to speak to a human representative immediately!",
            "member_name": "Sarah Johnson"
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['answer'][:200]}...")
        print(f"🔧 Tools Used: {data['tools_used']}")
        print(f"🎫 Ticket Created: {data['ticket_created']}")
        if data['ticket_info']:
            print(f"📄 Ticket Info: {data['ticket_info']}")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
    
    # Test 3: Explicit Staff Request (should create ticket)
    print("\n👥 Test 3: Explicit Staff Request")
    print("-" * 30)
    
    response = requests.post(
        f"{BASE_URL}/api/v2/chat",
        json={
            "message": "Can you please create a support ticket for me? I need help with my account.",
            "member_name": "Michael Brown"
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['answer'][:200]}...")
        print(f"🔧 Tools Used: {data['tools_used']}")
        print(f"🎫 Ticket Created: {data['ticket_created']}")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")
    
    # Test 4: Complex Query (should use policy search)
    print("\n🔍 Test 4: Complex Policy Query")
    print("-" * 30)
    
    response = requests.post(
        f"{BASE_URL}/api/v2/chat",
        json={
            "message": "What are the rules for board meetings and how often are they held?",
            "member_name": "Emily Davis"
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['answer'][:200]}...")
        print(f"🔧 Tools Used: {data['tools_used']}")
        print(f"📚 Sources: {len(data['sources'])} found")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

def test_ticket_stats():
    """Test the ticket statistics endpoint."""
    
    print("\n📊 Testing Ticket Statistics")
    print("-" * 30)
    
    response = requests.get(f"{BASE_URL}/api/v2/tickets/stats")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Total Tickets: {data['total_tickets']}")
        print(f"📂 Open Tickets: {data['open_tickets']}")
        print(f"✅ Closed Tickets: {data['closed_tickets']}")
        if data['recent_tickets']:
            print(f"📝 Recent Tickets: {len(data['recent_tickets'])}")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

def test_tools():
    """Test the tools testing endpoint."""
    
    print("\n🔧 Testing All Tools")
    print("-" * 30)
    
    response = requests.post(f"{BASE_URL}/api/v2/tools/test")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Overall Status: {data['overall_status']}")
        
        for tool_name, result in data['test_results'].items():
            status_emoji = "✅" if result['status'] == 'success' else "❌"
            print(f"{status_emoji} {tool_name}: {result['status']}")
            if 'error' in result:
                print(f"   Error: {result['error']}")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

def get_agent_info():
    """Get information about the enhanced agent."""
    
    print("\n🤖 Agent Information")
    print("-" * 30)
    
    response = requests.get(f"{BASE_URL}/api/v2/info")
    
    if response.status_code == 200:
        data = response.json()
        print(f"📛 Name: {data['agent_name']}")
        print(f"🔢 Version: {data['version']}")
        print(f"🛠️ Tools Available: {len(data['available_tools'])}")
        
        for tool in data['available_tools']:
            print(f"\n🔧 {tool['name']}:")
            print(f"   📝 {tool['description']}")
            print(f"   💡 Use Cases: {', '.join(tool['use_cases'][:2])}...")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

if __name__ == "__main__":
    try:
        # Check if API is running
        health_response = requests.get(f"{BASE_URL}/health", timeout=5)
        if health_response.status_code != 200:
            print("❌ API is not running. Please start the FastAPI server first.")
            exit(1)
        
        print("🚀 API is running. Starting tests...")
        
        # Run all tests
        get_agent_info()
        test_tools()
        test_enhanced_chat()
        test_ticket_stats()
        
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
        print("=" * 50)
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        print("Please ensure the FastAPI server is running on http://localhost:8000")
    except KeyboardInterrupt:
        print("\n🛑 Tests interrupted by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
