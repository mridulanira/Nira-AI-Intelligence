"""Multi-page Streamlit application for Association AI Intelligence Engine."""

import streamlit as st
import pandas as pd
import requests
import json
from typing import Dict, Any, List
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="Association AI Intelligence Engine",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API configuration
API_BASE_URL = "http://localhost:8000"

def api_request(endpoint: str, method: str = "GET", data: Dict[str, Any] = None) -> Dict[str, Any]:
    """Make API request to FastAPI backend."""
    url = f"{API_BASE_URL}{endpoint}"
    headers = {"Content-Type": "application/json"}
    
    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=data)
        else:
            raise ValueError(f"Unsupported method: {method}")
        
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {str(e)}")
        return {}

def member_copilot_page():
    """Page 1: Member Copilot - Chat interface."""
    st.title("🤖 Member Copilot")
    st.markdown("Ask questions about association documents and get AI-powered answers.")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message["role"] == "assistant" and "sources" in message:
                with st.expander("📚 Sources"):
                    for source in message["sources"]:
                        st.markdown(f"• {source}")
    
    # Chat input
    if prompt := st.chat_input("Ask about association policies, benefits, or procedures..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Prepare request data
                request_data = {
                    "query": prompt,
                    "max_context_docs": 5,
                    "similarity_threshold": 0.7,
                    "include_sources": True
                }
                
                # Make API request
                response = api_request("/api/v1/rag/query", "POST", request_data)
                
                if response and "answer" in response:
                    answer = response["answer"]
                    sources = response.get("sources", [])
                    
                    # Display answer
                    st.markdown(answer)
                    
                    # Add sources to chat history
                    message_data = {"role": "assistant", "content": answer}
                    if sources:
                        with st.expander("📚 Sources"):
                            for source in sources:
                                st.markdown(f"• {source}")
                        message_data["sources"] = sources
                    
                    # Add assistant message to chat history
                    st.session_state.messages.append(message_data)
                else:
                    st.error("Failed to get response from AI. Please try again.")
    
    # Clear chat button
    if st.button("Clear Chat", type="secondary"):
        st.session_state.messages = []
        st.rerun()

def staff_console_page():
    """Page 2: Staff Console - Analytics dashboard."""
    st.title("📊 Staff Console")
    st.markdown("Member analytics and retention risk dashboard.")
    
    # Initialize mock data
    if "member_data" not in st.session_state:
        st.session_state.member_data = create_mock_member_data()
    
    if "analysis_results" not in st.session_state:
        st.session_state.analysis_results = None
    
    # Display member data
    st.subheader("👥 Member Overview")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.dataframe(st.session_state.member_data, use_container_width=True)
    
    with col2:
        st.metric("Total Members", len(st.session_state.member_data))
        avg_login = st.session_state.member_data["Last Login Days"].mean()
        st.metric("Avg Days Since Login", f"{avg_login:.1f}")
        total_events = st.session_state.member_data["Events Attended"].sum()
        st.metric("Total Events Attended", total_events)
    
    # Analysis section
    st.subheader("🔍 Retention Risk Analysis")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        if st.button("🚀 Analyze All Members", type="primary"):
            with st.spinner("Analyzing retention risk..."):
                results = analyze_all_members(st.session_state.member_data)
                st.session_state.analysis_results = results
                st.rerun()
    
    with col2:
        if st.session_state.analysis_results is not None:
            st.success(f"Analysis complete! {len(st.session_state.analysis_results)} members analyzed.")
    
    # Display analysis results
    if st.session_state.analysis_results is not None:
        st.subheader("📈 Analysis Results")
        
        # Create results dataframe
        results_df = create_results_dataframe(
            st.session_state.member_data, 
            st.session_state.analysis_results
        )
        
        # Display with color coding
        st.dataframe(results_df, use_container_width=True)
        
        # Summary metrics
        st.subheader("📊 Risk Summary")
        
        risk_counts = results_df["Risk Level"].value_counts()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🟢 Low Risk", risk_counts.get("Low", 0))
        
        with col2:
            st.metric("🟡 Medium Risk", risk_counts.get("Medium", 0))
        
        with col3:
            st.metric("🔴 High Risk", risk_counts.get("High", 0))
        
        with col4:
            high_risk_pct = (risk_counts.get("High", 0) / len(results_df)) * 100
            st.metric("High Risk %", f"{high_risk_pct:.1f}%")
        
        # Export functionality
        if st.button("📥 Export Results"):
            csv = results_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"member_risk_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )

def create_mock_member_data() -> pd.DataFrame:
    """Create mock member data for demonstration."""
    members = [
        {"Name": "John Smith", "Last Login Days": 5, "Events Attended": 12},
        {"Name": "Sarah Johnson", "Last Login Days": 45, "Events Attended": 3},
        {"Name": "Michael Brown", "Last Login Days": 120, "Events Attended": 1},
        {"Name": "Emily Davis", "Last Login Days": 15, "Events Attended": 8},
        {"Name": "Robert Wilson", "Last Login Days": 60, "Events Attended": 2},
        {"Name": "Jessica Martinez", "Last Login Days": 3, "Events Attended": 15},
        {"Name": "David Anderson", "Last Login Days": 90, "Events Attended": 4},
        {"Name": "Lisa Thompson", "Last Login Days": 30, "Events Attended": 6},
        {"Name": "James Garcia", "Last Login Days": 180, "Events Attended": 0},
        {"Name": "Maria Rodriguez", "Last Login Days": 10, "Events Attended": 10}
    ]
    
    return pd.DataFrame(members)

def analyze_all_members(member_df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Analyze retention risk for all members."""
    results = []
    
    for _, member in member_df.iterrows():
        # Create risk factors based on member data
        factors = {
            "inactivity": min(100, member["Last Login Days"] / 2),  # Scale inactivity
            "engagement_decline": max(0, 100 - (member["Events Attended"] * 10)),
            "complaint_history": 20,  # Mock data
            "payment_issues": 15,   # Mock data
            "support_tickets": 10    # Mock data
        }
        
        # Make API request for each member
        member_id = member["Name"].lower().replace(" ", "_")
        response = api_request(f"/api/v1/analytics/retention-risk/{member_id}", "POST", {"factors": factors})
        
        if response:
            results.append({
                "member_id": member_id,
                "name": member["Name"],
                "risk_score": response.get("risk_score", 0),
                "risk_level": response.get("risk_level", "Unknown"),
                "recommendations": response.get("recommendations", [])
            })
        else:
            # Fallback calculation if API fails
            risk_score = sum(factors.values()) / len(factors)
            if risk_score < 40:
                risk_level = "Low"
            elif risk_score < 70:
                risk_level = "Medium"
            else:
                risk_level = "High"
            
            results.append({
                "member_id": member_id,
                "name": member["Name"],
                "risk_score": risk_score,
                "risk_level": risk_level,
                "recommendations": [f"Monitor {member['Name']}'s activity"]
            })
    
    return results

def create_results_dataframe(member_df: pd.DataFrame, analysis_results: List[Dict[str, Any]]) -> pd.DataFrame:
    """Create results dataframe combining member data and analysis."""
    results = []
    
    for _, member in member_df.iterrows():
        member_id = member["Name"].lower().replace(" ", "_")
        
        # Find corresponding analysis result
        analysis = next(
            (r for r in analysis_results if r["member_id"] == member_id),
            None
        )
        
        if analysis:
            risk_level = analysis["risk_level"]
            recommendations = "; ".join(analysis["recommendations"][:2])  # Limit to 2 recommendations
        else:
            risk_level = "Unknown"
            recommendations = "No analysis available"
        
        results.append({
            "Name": member["Name"],
            "Last Login Days": member["Last Login Days"],
            "Events Attended": member["Events Attended"],
            "Risk Level": risk_level,
            "Risk Score": f"{analysis.get('risk_score', 0):.1f}" if analysis else "N/A",
            "Recommended Action": recommendations
        })
    
    return pd.DataFrame(results)

def main():
    """Main application router."""
    st.sidebar.title("🤖 Association AI Intelligence")
    st.sidebar.markdown("---")
    
    # Page navigation
    page = st.sidebar.radio(
        "Navigate to:",
        ["🤖 Member Copilot", "📊 Staff Console"],
        index=0
    )
    
    # API Status indicator
    with st.sidebar:
        st.markdown("---")
        st.markdown("**API Status**")
        
        try:
            response = requests.get(f"{API_BASE_URL}/health", timeout=5)
            if response.status_code == 200:
                st.success("🟢 Connected")
            else:
                st.error("🔴 API Error")
        except:
            st.error("🔴 Disconnected")
        
        st.markdown(f"**Endpoint:** `{API_BASE_URL}`")
    
    # Route to appropriate page
    if page == "🤖 Member Copilot":
        member_copilot_page()
    elif page == "📊 Staff Console":
        staff_console_page()

if __name__ == "__main__":
    main()
