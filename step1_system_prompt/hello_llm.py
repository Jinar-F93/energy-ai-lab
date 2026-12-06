import ollama  # the library that talks to Ollama on your laptop

MODEL = "llama3.1:8b"  # the model you downloaded

question = "In 3 sentences: what is an energy baseline (EnB) in ISO 50006?"

# Send one message to the model and wait for the answer
response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": question}],
)

print("QUESTION:", question)
print("ANSWER:", response["message"]["content"])