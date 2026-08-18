from config import CHAT_MODEL
from memory import get_history
import logging
import ollama
def answer_qestion(question,documents):
    
    system_prompt = """
    You are an AI assistant.

    Answer only using the provided context.

    If the answer is not found in the context,
    reply exactly:

    "I couldn't find that information in the transcript."
    Do not use outside knowledge.
    Do not make up information.
    """
    context="\n\n".join(documents)
       
    prompt = f"""
    Context:
    {context}

    Question:
    {question}
    """
    history=get_history()
    logging.info(f"Conversation history contains {len(history)} messages.")
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ] + history + [
        {
            "role": "user",
            "content": prompt
        }
    ]
    logging.info("Generating answer...")
    try:
      response = ollama.chat(
    model=CHAT_MODEL,
    messages=messages
        
)
    except Exception as e:
        logging.error(f"Failed to generate answer: {e}")
        return "Unable to generate an answer at this time."
    
    answer = response["message"]["content"]
    logging.info("Answer generated successfully.")

    return answer 