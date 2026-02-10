import streamlit as st

from src.retriever import get_relevant_context
from src.generator import generate_thesis_answer

# 1. Page Configuration
st.set_page_config(page_title="Thesis RAG Agent", layout="wide")

st.title("🎓 Thesis Intelligence Engine")
st.caption("Ask questions specifically about your uploaded PDFs.")

# 2. Initialize Chat History
# This ensures previous messages don't disappear when you click buttons
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Display Chat History
# Re-draws the conversation every time the app refreshes
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. The Main Chat Loop
if user_input := st.chat_input("Ask about your literature review, methodology, etc..."):
    
    # --- A. User Step ---
    # Display user message immediately
    st.chat_message("user").markdown(user_input)
    # Save to history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # --- B. Assistant Step ---
    with st.chat_message("assistant"):
        with st.spinner("Analyzing documents..."):
            try:
                # 1. Retrieve 
                # We get the text context AND the source objects
                context_text, sources = get_relevant_context(user_input)
                
                # 2. Generate (The Author)
                answer = generate_thesis_answer(user_input, context_text)
                
                # 3. Display Answer
                st.markdown(answer)
                
                # 4. Optional: Show Citations in a dropdown
                if sources:
                    with st.expander("📚 View Source Snippets"):
                        for i, doc in enumerate(sources):
                            source_name = doc.metadata.get('source', 'Unknown Source')
                            page_num = doc.metadata.get('page', '?')
                            st.markdown(f"**Source {i+1}** ({source_name}, Page {page_num})")
                            st.caption(doc.page_content[:300] + "...") # Show first 300 chars
                
                # 5. Save to history
                st.session_state.messages.append({"role": "assistant", "content": answer})

            except Exception as e:
                st.error(f"An error occurred: {e}")