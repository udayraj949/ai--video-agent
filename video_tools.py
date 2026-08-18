from retriever import retrieve


def retrieve_video_information(question,video_id):
    documents, metadatas = retrieve(question,video_id)

    return {
        "documents": documents,
        "metadatas": metadatas
    }

tools = [
    {
        "type": "function",
        "function": {
            "name": "retrieve_video_information",
            "description": "Retrieve relevant information from the YouTube video transcript.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The question to search for in the video transcript."
                    },
                
                },
                "required": ["question"]
            }
        }
    }
]
