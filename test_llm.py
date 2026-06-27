from services.llm_service import LLMService

print("Program started")

llm = LLMService()

print("Calling Ollama...")

response = llm.generate_insights("Explain the Iris dataset.")

print("Received response:")
print(response)