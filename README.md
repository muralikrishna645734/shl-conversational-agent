# SHL Conversational Recommendation Agent

## Features

- Conversational assessment recommendation
- Semantic search using FAISS
- Gemini-powered explanations
- Assessment comparison
- Clarification questions
- Conversation refinement
- FastAPI REST API
- Swagger UI

## Installation

pip install -r requirements.txt

## Run

uvicorn app.main:app --reload

## API

GET /health

POST /chat

## Example Request

{
  "messages":[
    {
      "role":"user",
      "content":"Hiring Java developer"
    }
  ]
}

## Tech Stack

FastAPI

Sentence Transformers

FAISS

Gemini

Python