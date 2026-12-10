from google.adk.agents.llm_agent import Agent
# adk create/run/web agent_name - web gives us gui for chat/testing with short term memory ,
# sessions , make graph of agents , tracks msg , does tracing(langsmith) too
# adk api_server --port 8003 - sets up a fast api service 
# liteLLm - its how we can talk to other llms like gemini, claude, llama, etc vis standard interface.
root_agent = Agent(
    model='gemini-3.5-flash',
    #model = liteLLm(model='gemini-3.5-flash', provider='google'),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    generation_config={ # added
        'temperature': 0.7,
        'max_output_tokens': 512,   
    }
)
