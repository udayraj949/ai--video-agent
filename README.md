# AI Video Agent

An AI-powered video assistant that uses a domain-specific agentic workflow to understand YouTube videos, generate summaries, and answer questions based on the video's content.

## Overview

AI Video Agent allows users to provide a YouTube video and interact with its content using natural-language questions.

The application processes the video, converts its audio into a transcript, generates a summary, stores the transcript as searchable chunks in ChromaDB, and uses an AI agent to retrieve relevant information when the user asks a question.

The goal of the project is to build a domain-specific AI agent for video understanding and question answering.

## Key Features

- YouTube video processing
- Audio extraction from YouTube videos
- Speech-to-text transcription using Whisper
- AI-generated video summaries
- Transcript chunking for retrieval
- Embedding-based semantic search
- ChromaDB vector database
- Agentic tool selection
- Retrieval-Augmented Generation (RAG)
- Conversation memory
- Grounded question answering
- Streamlit-based user interface
- Local LLM integration using Ollama

## Architecture

```text
                YouTube Video
                      |
                      v
                YouTube Downloader
                      |
                      v
                  Audio File
                      |
                      v
                   Whisper
                      |
                      v
                  Transcript
                   /      \
                  /        \
                 v          v
             Summary      Chunking
                 |           |
                 v           v
             Summary     Embeddings
                             |
                             v
                         ChromaDB
                             |
                             |
User Question --------------+
        |
        v
    AI Agent
        |
        v
retrieve_video_information
        |
        v
   ChromaDB Search
        |
        v
 Relevant Transcript Chunks
        |
        v
       LLM
        |
        v
    Final Answer
