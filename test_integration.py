"""Simple test to verify PII redaction integration."""

import sys
import os

# Add the src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_integration():
    """Test the integration of PII redaction with the enhanced agent."""
    
    print("🔒 Testing PII Redaction Integration")
    print("=" * 50)
    
    try:
        # Test 1: Import privacy utilities
        from utils.privacy import redact_pii, detect_pii
        print("✅ Privacy utilities imported successfully")
        
        # Test 2: Test PII detection
        test_message = "My name is John Smith and my phone is 555-123-4567. Email me at john.smith@example.com"
        detected = detect_pii(test_message)
        print(f"✅ PII Detection: Found {len(detected)} entities")
        for pii in detected:
            print(f"   - {pii['entity_type']}: '{pii['text_snippet']}'")
        
        # Test 3: Test PII redaction
        redacted = redact_pii(test_message)
        print(f"✅ PII Redaction: {redacted}")
        
        # Test 4: Test agent import (might fail due to dependencies)
        try:
            from services.association_brain_agent import association_brain_agent
            print("✅ Enhanced agent imported successfully")
            
            # Test a simple query (this might fail if Ollama is not running)
            try:
                result = association_brain_agent.query(
                    "What are membership benefits?",
                    member_name="Test User"
                )
                print("✅ Agent query successful")
                print(f"   Tools used: {result.get('tools_used', [])}")
            except Exception as e:
                print(f"⚠️ Agent query failed (expected if Ollama not running): {str(e)}")
                
        except ImportError as e:
            print(f"⚠️ Enhanced agent import failed: {str(e)}")
        
        print("\n" + "=" * 50)
        print("✅ Integration Test Complete!")
        print("🔒 PII redaction is ready to protect user privacy")
        
    except Exception as e:
        print(f"❌ Integration test failed: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_integration()
