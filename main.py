from ollama import chat

print("AI Chatbot")
messages = []

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    messages.append({"role": "user", "content": question})

    response = chat(
        model="llama3.2:3b",
        messages=messages
    )

    answer = response["message"]["content"]

    print("\nAI:", answer, "\n")

    messages.append({"role": "assistant", "content": answer})