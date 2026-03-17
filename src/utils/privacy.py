"""Privacy utilities for PII redaction and data protection."""

import re
from typing import Dict, List, Optional, Tuple
from presidio_analyzer import AnalyzerEngine, RecognizerResult
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import RecognizerResult, OperatorConfig

from src.core.logger import get_logger

logger = get_logger()

class PIIRedactor:
    """PII redaction utility using Presidio for privacy protection."""
    
    def __init__(self):
        """Initialize the PII redactor with analyzer and anonymizer."""
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()
        
        # Configure supported PII entities
        self.supported_entities = [
            "PHONE_NUMBER",
            "EMAIL_ADDRESS", 
            "PERSON",
            "LOCATION",  # Added for additional privacy
            "IBAN_CODE",  # Financial information
            "CREDIT_CARD"
        ]
        
        logger.info("PII Redactor initialized with Presidio")
    
    def redact_pii(self, text: str, custom_entities: Optional[List[str]] = None) -> str:
        """
        Detect and redact PII from text using Presidio.
        
        Args:
            text: Input text that may contain PII
            custom_entities: Optional list of additional entities to redact
            
        Returns:
            Text with PII redacted/replaced with placeholders
        """
        if not text or not isinstance(text, str):
            return text
        
        try:
            # Use custom entities if provided, otherwise use defaults
            entities_to_redact = custom_entities or self.supported_entities
            
            # Analyze text for PII
            analyzer_results = self.analyzer.analyze(
                text=text,
                entities=entities_to_redact,
                language='en'
            )
            
            # Filter results to only include our target entities
            filtered_results = [
                result for result in analyzer_results
                if result.entity_type in entities_to_redact
            ]
            
            if not filtered_results:
                logger.debug("No PII detected in text")
                return text
            
            # Configure anonymization operators
            operators = self._get_anonymization_operators()
            
            # Anonymize the text
            anonymized_result = self.anonymizer.anonymize(
                text=text,
                analyzer_results=filtered_results,
                operators=operators
            )
            
            redacted_text = anonymized_result.text
            
            # Log redaction summary (without the actual PII)
            pii_summary = self._create_pii_summary(filtered_results)
            logger.info(f"PII redaction completed: {pii_summary}")
            
            return redacted_text
            
        except Exception as e:
            logger.error(f"Error during PII redaction: {str(e)}")
            # Return original text if redaction fails
            return text
    
    def _get_anonymization_operators(self) -> Dict[str, OperatorConfig]:
        """
        Configure anonymization operators for different PII types.
        
        Returns:
            Dictionary mapping entity types to their anonymization configurations
        """
        return {
            "PHONE_NUMBER": OperatorConfig("replace", {"new_value": "<PHONE_NUMBER>"}),
            "EMAIL_ADDRESS": OperatorConfig("replace", {"new_value": "<EMAIL_ADDRESS>"}),
            "PERSON": OperatorConfig("replace", {"new_value": "<PERSON>"}),
            "LOCATION": OperatorConfig("replace", {"new_value": "<LOCATION>"}),
            "IBAN_CODE": OperatorConfig("replace", {"new_value": "<IBAN_CODE>"}),
            "CREDIT_CARD": OperatorConfig("replace", {"new_value": "<CREDIT_CARD>"})
        }
    
    def _create_pii_summary(self, results: List[RecognizerResult]) -> str:
        """
        Create a summary of detected PII for logging (without actual values).
        
        Args:
            results: List of PII detection results
            
        Returns:
            Summary string of detected PII types and counts
        """
        entity_counts = {}
        for result in results:
            entity_type = result.entity_type
            entity_counts[entity_type] = entity_counts.get(entity_type, 0) + 1
        
        summary_parts = []
        for entity_type, count in entity_counts.items():
            summary_parts.append(f"{count} {entity_type.lower()}(s)")
        
        return f"Redacted {', '.join(summary_parts)}"
    
    def detect_pii(self, text: str) -> List[Dict[str, any]]:
        """
        Detect PII in text without redacting it.
        
        Args:
            text: Input text to analyze
            
        Returns:
            List of detected PII entities with their positions and types
        """
        if not text or not isinstance(text, str):
            return []
        
        try:
            results = self.analyzer.analyze(
                text=text,
                entities=self.supported_entities,
                language='en'
            )
            
            detected_pii = []
            for result in results:
                detected_pii.append({
                    "entity_type": result.entity_type,
                    "start": result.start,
                    "end": result.end,
                    "confidence": result.score,
                    "text_snippet": text[result.start:result.end]
                })
            
            return detected_pii
            
        except Exception as e:
            logger.error(f"Error during PII detection: {str(e)}")
            return []
    
    def redact_custom_patterns(self, text: str, patterns: Dict[str, str]) -> str:
        """
        Redact custom regex patterns in addition to Presidio PII.
        
        Args:
            text: Input text
            patterns: Dictionary mapping pattern names to regex patterns
            
        Returns:
            Text with custom patterns redacted
        """
        redacted_text = text
        
        for pattern_name, pattern in patterns.items():
            try:
                # Replace all matches of the pattern
                redacted_text = re.sub(
                    pattern,
                    f"<{pattern_name.upper()}>",
                    redacted_text,
                    flags=re.IGNORECASE
                )
            except Exception as e:
                logger.warning(f"Failed to apply custom pattern {pattern_name}: {str(e)}")
        
        return redacted_text

# Global instance for easy import
pii_redactor = PIIRedactor()

def redact_pii(text: str, custom_entities: Optional[List[str]] = None) -> str:
    """
    Convenience function to redact PII from text.
    
    Args:
        text: Input text containing potential PII
        custom_entities: Optional list of additional entities to redact
        
    Returns:
        Text with PII redacted
    """
    return pii_redactor.redact_pii(text, custom_entities)

def detect_pii(text: str) -> List[Dict[str, any]]:
    """
    Convenience function to detect PII in text.
    
    Args:
        text: Input text to analyze
        
    Returns:
        List of detected PII entities
    """
    return pii_redactor.detect_pii(text)

def redact_sensitive_data(text: str) -> str:
    """
    Comprehensive redaction function that handles both PII and common sensitive patterns.
    
    Args:
        text: Input text containing sensitive information
        
    Returns:
        Text with all sensitive data redacted
    """
    # First redact PII using Presidio
    redacted_text = redact_pii(text)
    
    # Then apply custom patterns for additional sensitive data
    custom_patterns = {
        "ssn": r"\b\d{3}-\d{2}-\d{4}\b",  # Social Security Number
        "driver_license": r"\b[A-Z]\d{7,8}\b",  # Driver's License pattern
        "passport": r"\b[A-Z][0-9]{7,9}\b",  # Passport pattern
        "api_key": r"\b[A-Za-z0-9]{32,}\b",  # Generic API key pattern
        "secret_token": r"\bsk-[A-Za-z0-9]{24,}\b"  # Stripe-like secret tokens
    }
    
    redacted_text = pii_redactor.redact_custom_patterns(redacted_text, custom_patterns)
    
    return redacted_text

def validate_text_privacy(text: str, max_pii_count: int = 5) -> Tuple[bool, str]:
    """
    Validate if text meets privacy requirements.
    
    Args:
        text: Input text to validate
        max_pii_count: Maximum allowed PII entities
        
    Returns:
        Tuple of (is_valid, reason)
    """
    detected_pii = detect_pii(text)
    
    if len(detected_pii) > max_pii_count:
        return False, f"Text contains {len(detected_pii)} PII entities (max allowed: {max_pii_count})"
    
    # Check for high-risk PII types
    high_risk_entities = ["CREDIT_CARD", "IBAN_CODE"]
    high_risk_count = sum(1 for pii in detected_pii if pii["entity_type"] in high_risk_entities)
    
    if high_risk_count > 0:
        return False, f"Text contains high-risk PII: {', '.join(set(pii['entity_type'] for pii in detected_pii if pii['entity_type'] in high_risk_entities))}"
    
    return True, "Text meets privacy requirements"

# Example usage and testing functions
def test_pii_redaction():
    """Test the PII redaction functionality."""
    test_cases = [
        "Call me at 555-123-4567 for more information",
        "My email is john.doe@example.com",
        "Contact Sarah Johnson at sarah.j@company.org or 212-555-0123",
        "John Smith's credit card ending in 1234",
        "My SSN is 123-45-6789 and I live at 123 Main St"
    ]
    
    print("🧪 Testing PII Redaction")
    print("=" * 50)
    
    for i, test_text in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test_text}")
        
        # Detect PII
        detected = detect_pii(test_text)
        print(f"Detected PII: {len(detected)} entities")
        for pii in detected:
            print(f"  - {pii['entity_type']}: '{pii['text_snippet']}' (confidence: {pii['confidence']:.2f})")
        
        # Redact PII
        redacted = redact_pii(test_text)
        print(f"Redacted: {redacted}")
        
        # Validate privacy
        is_valid, reason = validate_text_privacy(test_text)
        print(f"Privacy Check: {'✅' if is_valid else '❌'} {reason}")
    
    print("\n" + "=" * 50)
    print("✅ PII Redaction Testing Complete")

if __name__ == "__main__":
    test_pii_redaction()
