"""Enhanced RAG API endpoints using the AssociationBrain Agent."""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import asyncio

from src.services.association_brain_agent import association_brain_agent
from src.core.logger import get_logger
from src.utils.privacy import redact_pii, detect_pii, validate_text_privacy

logger = get_logger()
router = APIRouter(prefix="/api/v2", tags=["enhanced-rag"])

class ChatRequest(BaseModel):
    """Request model for enhanced chat with agent."""
    message: str = Field(..., description="The user's message or question")
    member_name: Optional[str] = Field(None, description="Optional member name for context")
    session_id: Optional[str] = Field(None, description="Optional session ID for conversation tracking")

class ChatResponse(BaseModel):
    """Response model for enhanced chat."""
    answer: str = Field(..., description="The agent's response")
    tools_used: List[str] = Field(default_factory=list, description="Tools used in generating response")
    sources: List[str] = Field(default_factory=list, description="Sources referenced in response")
    ticket_created: bool = Field(default=False, description="Whether a support ticket was created")
    ticket_info: Optional[str] = Field(None, description="Ticket information if created")
    session_id: Optional[str] = Field(None, description="Session ID for conversation tracking")
    privacy_info: Dict[str, Any] = Field(default_factory=dict, description="Privacy protection information")

class TicketStatsResponse(BaseModel):
    """Response model for ticket statistics."""
    total_tickets: int = Field(..., description="Total number of tickets")
    open_tickets: int = Field(..., description="Number of open tickets")
    closed_tickets: int = Field(..., description="Number of closed tickets")
    recent_tickets: List[Dict[str, Any]] = Field(default_factory=list, description="Recent tickets")

@router.post("/chat", response_model=ChatResponse)
async def enhanced_chat(request: ChatRequest, background_tasks: BackgroundTasks):
    """
    Enhanced chat endpoint using the AssociationBrain Agent.
    
    This endpoint uses a tool-calling agent that can:
    - Search association policies and documents
    - Create support tickets when members need staff assistance
    - Provide intelligent, context-aware responses
    
    The agent automatically determines when to use each tool based on the user's message.
    """
    try:
        logger.info(f"Enhanced chat request from member: {request.member_name or 'Anonymous'}")
        
        # Step 1: Detect PII in the original message
        detected_pii = detect_pii(request.message)
        
        # Step 2: Validate privacy requirements
        is_valid, privacy_reason = validate_text_privacy(request.message)
        if not is_valid:
            logger.warning(f"Privacy validation failed: {privacy_reason}")
            # Still process but log the issue
        
        # Step 3: Redact PII before sending to agent
        redacted_message = redact_pii(request.message)
        
        # Log privacy protection (without PII details)
        logger.info(f"Privacy protection applied: {len(detected_pii)} PII entities redacted")
        
        # Step 4: Process the redacted query using the agent
        result = association_brain_agent.query(
            query=redacted_message,
            member_name=request.member_name
        )
        
        # Log the response for monitoring
        logger.info(f"Agent response generated. Tools used: {result.get('tools_used', [])}")
        
        # Step 5: Create response with privacy information
        privacy_info = {
            "pii_detected": len(detected_pii) > 0,
            "pii_count": len(detected_pii),
            "pii_types": list(set(pii["entity_type"] for pii in detected_pii)),
            "privacy_valid": is_valid,
            "privacy_reason": privacy_reason,
            "redaction_applied": redacted_message != request.message
        }
        
        response = ChatResponse(
            answer=result.get("answer", ""),
            tools_used=result.get("tools_used", []),
            sources=result.get("sources", []),
            ticket_created=result.get("ticket_created", False),
            ticket_info=result.get("ticket_info"),
            session_id=request.session_id,
            privacy_info=privacy_info
        )
        
        # Add background task to log the interaction (with redacted message)
        if request.session_id:
            background_tasks.add_task(
                log_chat_interaction,
                session_id=request.session_id,
                member_name=request.member_name,
                message=redacted_message,  # Log redacted version
                response=response.answer,
                tools_used=response.tools_used
            )
        
        return response
        
    except Exception as e:
        logger.error(f"Error in enhanced chat: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request. Please try again."
        )

@router.get("/tickets/stats", response_model=TicketStatsResponse)
async def get_ticket_statistics():
    """
    Get statistics about support tickets created by the agent.
    
    Returns:
        - Total number of tickets
        - Number of open/closed tickets
        - Recent ticket information
    """
    try:
        stats = association_brain_agent.get_ticket_stats()
        
        return TicketStatsResponse(
            total_tickets=stats.get("total_tickets", 0),
            open_tickets=stats.get("open_tickets", 0),
            closed_tickets=stats.get("closed_tickets", 0),
            recent_tickets=stats.get("recent_tickets", [])
        )
        
    except Exception as e:
        logger.error(f"Error getting ticket stats: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve ticket statistics."
        )

@router.post("/tools/test")
async def test_tools():
    """
    Test endpoint to verify all agent tools are working correctly.
    
    This endpoint runs basic tests on both tools to ensure they're functioning:
    - Tests policy search with a sample query
    - Tests ticket creation with sample data
    """
    try:
        test_results = {}
        
        # Test policy search
        try:
            policy_result = association_brain_agent.query(
                "What are the membership benefits?",
                member_name="Test User"
            )
            test_results["policy_search"] = {
                "status": "success",
                "tools_used": policy_result.get("tools_used", []),
                "has_answer": bool(policy_result.get("answer"))
            }
        except Exception as e:
            test_results["policy_search"] = {
                "status": "error",
                "error": str(e)
            }
        
        # Test ticket creation
        try:
            ticket_result = association_brain_agent.query(
                "I'm very frustrated with the service and want to speak to a human representative",
                member_name="Test User"
            )
            test_results["ticket_creation"] = {
                "status": "success",
                "ticket_created": ticket_result.get("ticket_created", False),
                "tools_used": ticket_result.get("tools_used", [])
            }
        except Exception as e:
            test_results["ticket_creation"] = {
                "status": "error",
                "error": str(e)
            }
        
        return {
            "overall_status": "success" if all(
                result["status"] == "success" for result in test_results.values()
            ) else "partial_failure",
            "test_results": test_results
        }
        
    except Exception as e:
        logger.error(f"Error in tools test: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Tool testing failed."
        )

async def log_chat_interaction(
    session_id: str,
    member_name: Optional[str],
    message: str,
    response: str,
    tools_used: List[str]
):
    """
    Background task to log chat interactions for analytics and monitoring.
    
    This could be extended to save to a database, send to analytics, etc.
    """
    try:
        log_entry = {
            "session_id": session_id,
            "member_name": member_name,
            "timestamp": asyncio.get_event_loop().time(),
            "message": message,
            "response": response[:500],  # Truncate for logging
            "tools_used": tools_used,
            "message_length": len(message),
            "response_length": len(response)
        }
        
        logger.info(f"Chat interaction logged: {log_entry}")
        
        # Here you could add database logging, analytics tracking, etc.
        
    except Exception as e:
        logger.error(f"Error logging chat interaction: {str(e)}")

# Example usage documentation for the enhanced agent
@router.get("/info", tags=["info"])
async def get_agent_info():
    """
    Get information about the enhanced AssociationBrain Agent.
    
    Returns details about:
    - Available tools and their purposes
    - Agent capabilities and behavior
    - Usage guidelines
    """
    return {
        "agent_name": "AssociationBrain Agent",
        "version": "2.0",
        "capabilities": [
            "Tool-calling agent with decision-making capabilities",
            "Automatic policy search and document retrieval",
            "Intelligent support ticket creation",
            "Context-aware responses",
            "Frustration detection and escalation"
        ],
        "available_tools": [
            {
                "name": "search_association_policies",
                "description": "Searches through association documents and policies",
                "use_cases": [
                    "Questions about association rules and procedures",
                    "Inquiries about member benefits",
                    "Event and activity information",
                    "Policy and regulation questions"
                ]
            },
            {
                "name": "create_support_ticket",
                "description": "Creates support tickets for staff assistance",
                "use_cases": [
                    "Member frustration or dissatisfaction",
                    "Explicit requests for human assistance",
                    "Issues requiring staff intervention",
                    "Escalation requests"
                ]
            }
        ],
        "behavior_guidelines": [
            "Always searches for policy information first for factual questions",
            "Creates tickets only when genuinely necessary",
            "Maintains professional and empathetic tone",
            "Provides clear next steps and expectations",
            "Acknowledges member feelings and concerns"
        ],
        "endpoints": {
            "chat": "POST /api/v2/chat - Main chat interface",
            "ticket_stats": "GET /api/v2/tickets/stats - Ticket statistics",
            "tools_test": "POST /api/v2/tools/test - Test all tools"
        }
    }
