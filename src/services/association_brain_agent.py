"""Enhanced AssociationBrain Agent with Tool-Calling capabilities."""

import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_agent, AgentState
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import ChatOllama

from src.db.vector_store import VectorStore
from src.core.config import get_settings
from src.core.logger import get_logger

logger = get_logger()
settings = get_settings()

# Initialize vector store for policy search
vector_store = VectorStore()

@tool
def create_support_ticket(member_name: str, issue_description: str) -> str:
    """
    Create a support ticket for a member who needs staff assistance.
    
    Use this tool when:
    - A member expresses frustration or dissatisfaction
    - A member explicitly asks for staff help or human assistance
    - A member's issue cannot be resolved with automated responses
    - A member requests to speak with a representative
    - A member indicates they want to escalate an issue
    
    Args:
        member_name: The name of the member requesting support
        issue_description: Detailed description of the member's issue or concern
        
    Returns:
        Confirmation message with ticket ID and next steps
    """
    try:
        # Create ticket data
        ticket_data = {
            "ticket_id": f"TICKET-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            "member_name": member_name,
            "issue_description": issue_description,
            "status": "open",
            "priority": "normal",
            "created_at": datetime.now().isoformat(),
            "assigned_to": None,
            "resolution": None
        }
        
        # Ensure tickets directory exists
        tickets_dir = os.path.join(os.getcwd(), "data", "tickets")
        os.makedirs(tickets_dir, exist_ok=True)
        
        # Load existing tickets
        tickets_file = os.path.join(tickets_dir, "tickets.json")
        tickets = []
        
        if os.path.exists(tickets_file):
            try:
                with open(tickets_file, 'r', encoding='utf-8') as f:
                    tickets = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                tickets = []
        
        # Add new ticket
        tickets.append(ticket_data)
        
        # Save tickets
        with open(tickets_file, 'w', encoding='utf-8') as f:
            json.dump(tickets, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Support ticket created: {ticket_data['ticket_id']} for {member_name}")
        
        return (f"✅ Support ticket created successfully!\n"
                f"Ticket ID: {ticket_data['ticket_id']}\n"
                f"A staff member will contact you within 24 hours.\n"
                f"You can reference this ticket ID for follow-up inquiries.")
    
    except Exception as e:
        logger.error(f"Error creating support ticket: {str(e)}")
        return f"❌ Error creating support ticket: {str(e)}. Please try again or contact staff directly."

@tool
def search_association_policies(query: str, max_results: int = 5) -> str:
    """
    Search association policies and documents to answer member questions.
    
    Use this tool for:
    - Questions about association rules, policies, or procedures
    - Inquiries about member benefits and privileges
    - Questions about events, meetings, or activities
    - Requests for information from association documents
    - Any factual questions that can be answered from stored documents
    
    Args:
        query: The search query or question from the member
        max_results: Maximum number of relevant documents to retrieve (default: 5)
        
    Returns:
        Relevant information from association policies and documents
    """
    try:
        # Initialize vector store if not already done
        vector_store.initialize()
        
        # Search for relevant documents
        results = vector_store.query(
            query_text=query,
            n_results=max_results,
            where=None,  # No filters for general search
            include_metadata=True
        )
        
        if not results or not results.get('documents') or not results['documents'][0]:
            return ("I couldn't find specific information about your query in our association documents. "
                   "This might be because:\n"
                   "• The information hasn't been added to our system yet\n"
                   "• The query needs to be rephrased\n"
                   "• This requires staff assistance\n\n"
                   "Would you like me to create a support ticket so a staff member can help you?")
        
        # Format the results
        documents = results['documents'][0]
        metadata = results['metadatas'][0] if results.get('metadatas') else [None] * len(documents)
        
        response_parts = ["Based on association policies and documents:\n"]
        
        for i, (doc, meta) in enumerate(zip(documents, metadata), 1):
            response_parts.append(f"{i}. {doc}")
            
            # Add source information if available
            if meta and 'source' in meta:
                response_parts.append(f"   📄 Source: {meta['source']}")
            elif meta and 'filename' in meta:
                response_parts.append(f"   📄 Source: {meta['filename']}")
            
            response_parts.append("")  # Add spacing
        
        # Add disclaimer
        response_parts.append(
            "\n💡 **Note**: This information is based on stored association documents. "
            "If you need more specific or current information, please don't hesitate to ask for staff assistance."
        )
        
        return "\n".join(response_parts)
    
    except Exception as e:
        logger.error(f"Error searching policies: {str(e)}")
        return (f"❌ Error searching association policies: {str(e)}\n\n"
                "Please try rephrasing your question or request staff assistance for more help.")

class AssociationBrainAgent:
    """Enhanced AssociationBrain with Tool-Calling Agent capabilities."""
    
    def __init__(self):
        """Initialize the agent with tools and model."""
        self.tools = [create_support_ticket, search_association_policies]
        self.model = ChatOllama(
            model=settings.llm_model,
            base_url=settings.ollama_base_url,
            temperature=0.7
        )
        # Skip complex agent setup for now - use simple tool-based logic
        logger.info("AssociationBrain Agent initialized with tool-calling capabilities")
    
    def _create_agent(self):
        """Create the tool-calling agent with appropriate prompt."""
        
        # System prompt that guides the agent's behavior
        system_prompt = """You are a helpful and professional Association AI Assistant for an association management system. Your role is to help members with their questions and needs.

You have access to the following tools:
1. **search_association_policies** - Use this to search through association documents, policies, and procedures to answer factual questions about the association.
2. **create_support_ticket** - Use this when a member expresses frustration, dissatisfaction, or explicitly asks for human staff assistance.

**Guidelines for tool usage:**

**When to use search_association_policies:**
- Questions about association rules, benefits, events, or procedures
- Factual inquiries that can be answered from stored documents
- Requests for information from association materials
- General questions about how the association operates

**When to use create_support_ticket:**
- Member expresses frustration, anger, or dissatisfaction
- Member explicitly asks for "staff help", "human assistance", "representative", or "agent"
- Member says they want to "talk to someone" or "speak with staff"
- Member indicates their issue cannot be resolved by automated responses
- Member requests escalation or supervisor assistance
- Multiple attempts to help have not resolved the issue

**Interaction Style:**
- Be empathetic, professional, and helpful
- If a member seems frustrated, acknowledge their feelings first
- Always try to help with policy search before suggesting a support ticket
- When creating a ticket, reassure the member that staff will help them
- Provide clear next steps and expectations

**Important:**
- Always search for information first if the question is factual
- Only create tickets when genuinely necessary for human assistance
- Be proactive in offering help but don't create tickets unnecessarily
- Maintain a professional and caring tone at all times

Current date: {current_date}"""

        # Create the prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt.format(current_date=datetime.now().strftime("%Y-%m-%d"))),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Create the agent using the new LangChain API
        agent = create_agent(
            llm=self.model,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create a simple runnable chain
        agent_chain = RunnablePassthrough.assign(
            agent_scratchpad=lambda x: x.get("intermediate_steps", [])
        ) | agent
        
        return agent_chain
    
    def query(self, query: str, member_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a member query using the tool-calling agent.
        
        Args:
            query: The member's question or request
            member_name: Optional member name for context
            
        Returns:
            Dictionary containing the response and metadata
        """
        try:
            # Prepare the input with member context if available
            if member_name:
                enhanced_query = f"Member {member_name} asks: {query}"
            else:
                enhanced_query = query
            
            # Simple implementation: try policy search first, then check for frustration
            result = {
                "answer": "",
                "tools_used": [],
                "sources": [],
                "ticket_created": False
            }
            
            # Check for frustration keywords that might indicate need for support ticket
            frustration_keywords = [
                "frustrated", "angry", "upset", "disappointed", "unhappy",
                "talk to human", "speak to staff", "representative", "agent",
                "customer service", "support ticket", "escalate"
            ]
            
            query_lower = enhanced_query.lower()
            needs_support = any(keyword in query_lower for keyword in frustration_keywords)
            
            if needs_support:
                # Create support ticket
                member_name_clean = member_name or "Anonymous Member"
                ticket_response = create_support_ticket.func(member_name_clean, enhanced_query)
                result["answer"] = ticket_response
                result["tools_used"].append("create_support_ticket")
                result["ticket_created"] = True
                result["ticket_info"] = ticket_response
            else:
                # Search policies
                search_response = search_association_policies.func(enhanced_query, max_results=5)
                result["answer"] = search_response
                result["tools_used"].append("search_association_policies")
                
                # Extract sources if present
                if "📄 Source:" in search_response:
                    lines = search_response.split('\n')
                    sources = [line.replace('📄 Source:', '').strip() 
                             for line in lines if line.strip().startswith('📄 Source:')]
                    result["sources"] = sources
            
            logger.info(f"Agent query processed successfully. Tools used: {result['tools_used']}")
            return result
            
        except Exception as e:
            logger.error(f"Error processing agent query: {str(e)}")
            return {
                "answer": f"I apologize, but I encountered an error while processing your request: {str(e)}. "
                         "Please try again or ask me to create a support ticket for staff assistance.",
                "error": str(e),
                "tools_used": [],
                "sources": [],
                "ticket_created": False
            }
    
    def get_ticket_stats(self) -> Dict[str, Any]:
        """Get statistics about created support tickets."""
        try:
            tickets_file = os.path.join(os.getcwd(), "data", "tickets", "tickets.json")
            
            if not os.path.exists(tickets_file):
                return {"total_tickets": 0, "open_tickets": 0, "closed_tickets": 0}
            
            with open(tickets_file, 'r', encoding='utf-8') as f:
                tickets = json.load(f)
            
            total = len(tickets)
            open_count = sum(1 for ticket in tickets if ticket.get('status') == 'open')
            closed_count = sum(1 for ticket in tickets if ticket.get('status') == 'closed')
            
            return {
                "total_tickets": total,
                "open_tickets": open_count,
                "closed_tickets": closed_count,
                "recent_tickets": tickets[-5:] if tickets else []
            }
            
        except Exception as e:
            logger.error(f"Error getting ticket stats: {str(e)}")
            return {"error": str(e)}

# Singleton instance for easy import
association_brain_agent = AssociationBrainAgent()
