import logging

conversation_history = []

def add_user_message(message):
    
  conversation_history.append(
    {"role": "user",
     
     "content":message
        
        
        
        
    }
  )
  logging.info("user message added to memory.")
  
def add_assistant_message(message):
    
    conversation_history.append(
       {"role":"assistant",
        "content":message
                  
       } 
    )
    logging.info("Assistent message added to memory.")
        
def get_history():
    
    return conversation_history

def clear_history():
    conversation_history.clear()
    logging.info("conversation memory cleared.")      
        
    