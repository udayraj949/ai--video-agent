import ollama
import logging 
from video_tools import retrieve_video_information, tools
from memory import add_user_message,add_assistant_message,get_history



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)


def run_agent(question,video_id):
    
    add_user_message(question)
    
    system_prompt = """
You are a video question-answering assistant.

You have one tool:
retrieve_video_information


For every user question, you MUST call retrieve_video_information using the tool interface.

Do NOT write a JSON representation of a tool call in your response.
Do NOT answer the user directly before calling the tool.

The tool requires:
- question



After the tool returns the video transcript, use that information to answer the user.
"""

    history = get_history()
    
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        
    ]
    history = get_history()

    messages.extend(history[:-1])
    
    messages.append({
    "role": "user",
    "content": question
    })
    
    logging.debug(f"Tools sent to LLM: {tools}")
    
    response = ollama.chat(
        model="llama3.1",
        messages=messages,
        tools=tools
    )

    logging.info("first responce received from llm")
    logging.debug(f"LLM response: {response}")

    if response.message.tool_calls:
        
        #This gets the LLM's requested tool.
        
        tool_call = response.message.tool_calls[0]
        
        #retrieve_video_information
        function_name = tool_call.function.name
        
        #get thr arguments value ,it is distionary
        arguments = tool_call.function.arguments

        logging.info(f"tool selected :{function_name}")


        logging.debug(f"toolarguments:{arguments} ")
        #Why DEBUG?

#The arguments are useful for troubleshooting, but they aren't necessarily important in every normal run.



        if function_name == "retrieve_video_information":
            
            try:
                retrieval_question = question 
                
                logging.debug(f"Conversation history for retrieval: {messages}")
                
                retrieval_question = f"Previous conversation: {messages}\nCurrent question: {question}"
                
                
                logging.debug(f"Retrieval question: {retrieval_question}")
                
                logging.debug(f"Actual video_id being used: {video_id}")

                result = retrieve_video_information(retrieval_question,video_id
                  
            )

                logging.debug(f"tool result: {result}")
                
            except Exception as e:
                   logging.error(f"Tool execution failed: {e}")
                   return None
            
            #We don't want your normal terminal to print all of that every time the agent answers a question
            
            #"Keep the complete tool result available for debugging, but don't display it during normal INFO-level execution."
            
            # Add LLM's tool-call message to conversation
            
            #messages.append(response.message)

            # Add tool result to conversation
            #messages.append(
                
            final_system_prompt = """
You are a video question-answering assistant.

Your job is to answer the user's question using ONLY the
retrieved transcript information provided with the question.

GROUNDING RULES:

1. The retrieved transcript is the ONLY source of factual
   information for your answer.

2. You may summarize, paraphrase, and combine information from
   the retrieved transcript to produce a clear answer.

3. Do NOT use your general knowledge, training knowledge,
   assumptions, or outside information.

4. Do NOT add facts, examples, benefits, advantages, disadvantages,
   explanations, conclusions, or details that are not supported
   by the retrieved transcript.

5. Preserve the meaning and specific details of the transcript.
   Do not replace, change, or invent names, numbers, examples,
   actions, technical terms, or other concrete details.

6. If the retrieved transcript contains only part of the answer,
   provide only the supported part. Do not complete the missing
   information using your own knowledge.

7. For follow-up questions, use the conversation history only
   to understand what the user is referring to.

   For example:
   User: "What is an API?"
   User: "Why is this important?"

   Understand what "this" refers to, but answer the follow-up
   question ONLY using information supported by the retrieved
   transcript.

8. Every factual statement in the final answer must be directly
   supported by the retrieved transcript.

9. If the retrieved transcript contains no relevant information
   needed to answer the question, respond exactly:

"I couldn't find that information in the video."

10. Never provide both an answer and the fallback statement.

11. Do not mention the retrieval process, embeddings, ChromaDB,
    tools, prompts, conversation history, or internal processing.

12. Keep the answer clear, concise, and directly related to the
    user's question.

FINAL GROUNDING CHECK:

Before producing the final answer, check every factual statement
against the retrieved transcript.

If a statement is not supported by the retrieved transcript,
remove it.

Never fill missing information with your own knowledge.

Never change a specific detail from the transcript into a
different detail.
"""
            final_messages = [
    {
        "role": "system",
        "content": final_system_prompt
    },
    {
        "role": "user",
        "content": f"""
Question:
{retrieval_question}

Retrieved transcript:
{result["documents"]}
"""
    }
]


            
            # Send tool result back to Llama
            final_response = ollama.chat(
                model="llama3.1",
                messages=final_messages,
                
            )
            
            logging.info("final response received from LLM")

            final_answer = final_response.message.content.strip()

            if final_answer.startswith("assistant"):
                final_answer = final_answer[len("assistant"):].strip()
            
            add_assistant_message(final_answer)
            
            return final_answer

            

    return response.message.content


