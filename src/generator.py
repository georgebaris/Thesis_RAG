# src/generator.py
import google.generativeai as genai
from src.config import GOOGLE_API_KEY, GENERATION_MODEL, SYSTEM_PROMPT

# Configure the API once when this module is imported
genai.configure(api_key=GOOGLE_API_KEY)

def generate_thesis_answer(query, context_text):
    """
    Calls the Gemini API with the System Prompt and Retrieved Context.
    """
    
    # Initialize the model with your specific System Instructions
    model = genai.GenerativeModel(
        model_name=GENERATION_MODEL,
        system_instruction=SYSTEM_PROMPT
    )
    
    # Construct the final message that the LLM sees
    # We explicitly label the context so the model knows what is evidence vs question
    final_prompt = f"""
    Here is the retrieved context from the thesis documents:
    
    <CONTEXT>
    {context_text}
    </CONTEXT>
    
    Based ONLY on the context above, answer the following question:
    
    <QUESTION>
    {query}
    </QUESTION>
    """
    
    # Generate the response
    response = model.generate_content(final_prompt)
    
    return response.text