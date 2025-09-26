import streamlit as st
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from dotenv import load_dotenv
import os
from together import Together  # To use the Together API
import time

# Load environment variables from .env file
load_dotenv()

# Fetch the API key from the environment variable
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY", "")

# Initialize the Together client if the API key is available
client = Together(api_key=TOGETHER_API_KEY) if TOGETHER_API_KEY else None

# Define the BlogState class
class BlogState(TypedDict):
    title: str
    outline: str
    content: str

# Function to generate blog outline using the Together API
def create_outline(state: BlogState) -> BlogState:
    # Fetch title
    title = state['title']
    
    # Call the model to generate an outline
    prompt = f'Generate a detailed outline for a blog on the topic - {title}'
    
    if client is not None:
        response = client.chat.completions.create(
            model="meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500,
        )
        outline = response.choices[0].message.content.strip()
    else:
        outline = "API key is missing or invalid."

    # Update state
    state['outline'] = outline

    return state

# Function to create the blog content using the Together API
def create_blog(state: BlogState) -> BlogState:
    title = state['title']
    outline = state['outline']
    
    prompt = f'Write a detailed blog on the title - {title} using the following outline: \n {outline}'
    
    if client is not None:
        response = client.chat.completions.create(
            model="meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=800,
        )
        content = response.choices[0].message.content.strip()
    else:
        content = "API key is missing or invalid."

    state['content'] = content

    return state

# Create the graph for the workflow
graph = StateGraph(BlogState)

# Add nodes to the graph
graph.add_node('create_outline', create_outline)
graph.add_node('create_blog', create_blog)

# Add edges to the graph
graph.add_edge(START, 'create_outline')
graph.add_edge('create_outline', 'create_blog')
graph.add_edge('create_blog', END)

# Compile the workflow
workflow = graph.compile()

# Streamlit UI
st.title('Automated Blog Generation')

# Initialize session state for message history
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

# Display the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

# User input for the blog title
user_input = st.chat_input('Type your blog title here:')

if user_input:
    # Add user message to message history
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)

    # Set up the state for the workflow and invoke it
    initial_state = {'title': user_input}

    # Stream outline creation
    with st.chat_message('assistant'):
        outline_placeholder = st.empty()  # Empty placeholder for streaming the outline
        outline_message = ''
        final_state = workflow.invoke(initial_state)
        
        # Simulate streaming the outline content
        outline = final_state['outline']
        for i in range(0, len(outline), 100):  # Stream 100 chars at a time
            outline_message = outline[:i + 100]  # Update the message progressively
            outline_placeholder.text(f"Outline: \n{outline_message}")
            time.sleep(0.1)  # Simulate delay
        st.session_state['message_history'].append({'role': 'assistant', 'content': f"Outline: \n{outline_message}"})

    # Stream blog content creation
    with st.chat_message('assistant'):
        blog_placeholder = st.empty()  # Empty placeholder for streaming the blog content
        blog_message = ''
        
        # Simulate streaming the blog content
        blog = final_state['content']
        for i in range(0, len(blog), 100):  # Stream 100 chars at a time
            blog_message = blog[:i + 100]  # Update the message progressively
            blog_placeholder.text(f"Blog Content: \n{blog_message}")
            time.sleep(0.1)  # Simulate delay

        st.session_state['message_history'].append({'role': 'assistant', 'content': f"Blog Content: \n{blog_message}"})
