import streamlit as st
import requests
import json
from pathlib import Path

# Configuration
API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="QA Agent - Test Generation System",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'kb_built' not in st.session_state:
    st.session_state.kb_built = False
if 'test_cases' not in st.session_state:
    st.session_state.test_cases = []
if 'html_content' not in st.session_state:
    st.session_state.html_content = ""

# Title and description
st.title("🤖 Autonomous QA Agent")
st.markdown("### AI-Powered Test Case & Selenium Script Generator")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("Backend API: " + API_URL)
    
    if st.button("🔄 Reset Knowledge Base"):
        st.session_state.kb_built = False
        st.session_state.test_cases = []
        st.success("Knowledge base reset!")

# Main content
tab1, tab2, tab3 = st.tabs(["📁 Upload & Build KB", "🧪 Generate Test Cases", "⚙️ Generate Scripts"])

# Tab 1: Upload Documents and Build Knowledge Base
with tab1:
    st.header("Step 1: Upload Documents")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Upload Support Documents")
        uploaded_docs = st.file_uploader(
            "Upload documentation files (MD, TXT, JSON, PDF)",
            accept_multiple_files=True,
            type=['md', 'txt', 'json', 'pdf']
        )
        
        if uploaded_docs:
            st.success(f"✅ {len(uploaded_docs)} documents uploaded")
            for doc in uploaded_docs:
                st.write(f"- {doc.name}")
    
    with col2:
        st.subheader("Upload HTML File")
        html_file = st.file_uploader(
            "Upload checkout.html",
            type=['html']
        )
        
        if html_file:
            st.success(f"✅ {html_file.name} uploaded")
            st.session_state.html_content = html_file.read().decode('utf-8')
            
            with st.expander("View HTML Preview"):
                st.code(st.session_state.html_content[:500] + "...", language='html')
    
    st.markdown("---")
    
    # Build Knowledge Base button
    if st.button("🔨 Build Knowledge Base", type="primary", use_container_width=True):
        if not uploaded_docs or not html_file:
            st.error("Please upload both support documents and HTML file!")
        else:
            with st.spinner("Building knowledge base... This may take a minute."):
                try:
                    # Prepare documents
                    documents = []
                    for doc in uploaded_docs:
                        content = doc.read().decode('utf-8')
                        documents.append({
                            'filename': doc.name,
                            'content': content,
                            'type': doc.name.split('.')[-1]
                        })
                    
                    # Call API
                    response = requests.post(
                        f"{API_URL}/build-knowledge-base",
                        json={
                            'html_content': st.session_state.html_content,
                            'documents': documents
                        }
                    )
                    
                    if response.status_code == 200:
                        st.session_state.kb_built = True
                        st.success("✅ Knowledge Base built successfully!")
                        st.balloons()
                    else:
                        st.error(f"Error: {response.text}")
                
                except Exception as e:
                    st.error(f"Error building knowledge base: {str(e)}")

# Tab 2: Generate Test Cases
with tab2:
    st.header("Step 2: Generate Test Cases")
    
    if not st.session_state.kb_built:
        st.warning("⚠️ Please build the knowledge base first (Tab 1)")
    else:
        st.success("✅ Knowledge base is ready!")
        
        # Query input
        query = st.text_area(
            "Enter your test case generation request:",
            placeholder="Example: Generate all positive and negative test cases for the discount code feature",
            height=100
        )
        
        col1, col2 = st.columns([3, 1])
        with col1:
            generate_btn = st.button("🧪 Generate Test Cases", type="primary", use_container_width=True)
        with col2:
            example_btn = st.button("💡 Use Example", use_container_width=True)
        
        if example_btn:
            query = "Generate comprehensive test cases for the discount code and payment features"
            st.rerun()
        
        if generate_btn and query:
            with st.spinner("Generating test cases..."):
                try:
                    response = requests.post(
                        f"{API_URL}/generate-test-cases",
                        json={'query': query}
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.session_state.test_cases = result['test_cases']
                        st.success(f"✅ Generated {len(st.session_state.test_cases)} test cases!")
                    else:
                        st.error(f"Error: {response.text}")
                
                except Exception as e:
                    st.error(f"Error generating test cases: {str(e)}")
        
        # Display test cases
        if st.session_state.test_cases:
            st.markdown("---")
            st.subheader("Generated Test Cases")
            
            for i, tc in enumerate(st.session_state.test_cases):
                with st.expander(f"📋 {tc.get('test_id', f'TC-{i+1}')} - {tc.get('feature', 'Unknown')}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Test Scenario:**", tc.get('test_scenario', 'N/A'))
                        st.write("**Type:**", tc.get('test_type', 'N/A'))
                        st.write("**Preconditions:**", tc.get('preconditions', 'N/A'))
                    
                    with col2:
                        st.write("**Expected Result:**", tc.get('expected_result', 'N/A'))
                        st.write("**Grounded In:**", tc.get('grounded_in', 'N/A'))
                    
                    st.write("**Test Steps:**")
                    for step_num, step in enumerate(tc.get('test_steps', []), 1):
                        st.write(f"{step_num}. {step}")

# Tab 3: Generate Selenium Scripts
with tab3:
    st.header("Step 3: Generate Selenium Script")
    
    if not st.session_state.test_cases:
        st.warning("⚠️ Please generate test cases first (Tab 2)")
    else:
        # Select test case
        test_case_options = [
            f"{tc.get('test_id', f'TC-{i+1}')} - {tc.get('feature', 'Unknown')}"
            for i, tc in enumerate(st.session_state.test_cases)
        ]
        
        selected_idx = st.selectbox(
            "Select a test case to generate Selenium script:",
            range(len(test_case_options)),
            format_func=lambda x: test_case_options[x]
        )
        
        selected_tc = st.session_state.test_cases[selected_idx]
        
        # Display selected test case
        with st.expander("📋 View Selected Test Case", expanded=True):
            st.json(selected_tc)
        
        # Generate script button
        if st.button("⚙️ Generate Selenium Script", type="primary", use_container_width=True):
            with st.spinner("Generating Selenium script..."):
                try:
                    response = requests.post(
                        f"{API_URL}/generate-script",
                        json={
                            'test_case': selected_tc,
                            'html_content': st.session_state.html_content
                        }
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        script = result['script']
                        
                        st.success("✅ Selenium script generated successfully!")
                        
                        # Display script
                        st.code(script, language='python')
                        
                        # Download button
                        st.download_button(
                            label="⬇️ Download Script",
                            data=script,
                            file_name=f"{selected_tc.get('test_id', 'test')}_selenium.py",
                            mime="text/x-python"
                        )
                    else:
                        st.error(f"Error: {response.text}")
                
                except Exception as e:
                    st.error(f"Error generating script: {str(e)}")

# Footer
st.markdown("---")
st.markdown("**Made with ❤️ using Streamlit, FastAPI, and AI**")