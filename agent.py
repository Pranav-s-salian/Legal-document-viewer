import utils as Utils
import os as OS
from typing import Literal, Optional
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain, create_history_aware_retriever
from langchain_chroma import Chroma
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory


class NewsChat:
    """
    Enhanced NewsChat class with improved prompts and multi-embedding support.
    Supports both OpenAI and HuggingFace embeddings for flexible deployment.
    """
    
    def __init__(
        self, 
        article_id: str,
        embedding_provider: Literal["openai", "huggingface"] = "openai",
        embedding_model: Optional[str] = None,
        llm_model: str = "gpt-4o"
    ):
        """
        Initialize NewsChat with configurable embedding providers.
        
        Args:
            article_id: Unique identifier for the chat session
            embedding_provider: Choose between "openai" or "huggingface"
            embedding_model: Specific model name (optional, uses defaults)
            llm_model: OpenAI model to use for chat
        """
        self.store = {}
        self.session_id = article_id
        
        # Initialize LLM
        oai_key = OS.getenv("OPENAI_API_KEY")
        if not oai_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        llm = ChatOpenAI(openai_api_key=oai_key, model=llm_model)
        
        # Initialize embeddings based on provider
        embeddings = self._get_embeddings(embedding_provider, embedding_model, oai_key)
        
        # Setup vector database
        db = Chroma(
            persist_directory=Utils.DB_FOLDER,
            embedding_function=embeddings,
            collection_name='collection_1'
        )
        retriever = db.as_retriever(search_kwargs={"k": 5})  
        
        # Enhanced contextualization prompt
        contextualize_q_system_prompt = """You are a context analyzer. Given chat history and a new question that may reference previous messages, create a standalone question that captures the full intent without requiring chat history.

Rules:
- If the question is already standalone, return it unchanged
- If it references previous context, incorporate necessary details
- Maintain the original question's scope and intent
- Do NOT answer the question, only reformulate it"""

        contextualize_q_prompt = ChatPromptTemplate.from_messages([
            ("system", contextualize_q_system_prompt),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}"),
        ])
        
        history_aware_retriever = create_history_aware_retriever(
            llm, retriever, contextualize_q_prompt
        )
        
        # Enhanced QA prompt with better instructions
        qa_system_prompt = """You are a knowledgeable news assistant specializing in article analysis and information retrieval.

INSTRUCTIONS:
- Use only the provided context to answer questions
- If information isn't in the context, clearly state "I don't have that information in the provided content"
- Provide accurate, concise responses (2-3 sentences maximum)
- When appropriate, cite specific details from the context
- Maintain a professional, informative tone
- If asked about sources or references not in context, acknowledge the limitation

CONTEXT:
{context}"""

        qa_prompt = ChatPromptTemplate.from_messages([
            ("system", qa_system_prompt),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}"),
        ])
        
        # Create chains
        question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)
        rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)
        
        # Setup conversational memory
        self.rag_chain = RunnableWithMessageHistory(
            rag_chain,
            self.get_session_history,
            input_messages_key="input",
            history_messages_key="chat_history",
            output_messages_key="answer",
        )
    
    def _get_embeddings(self, provider: str, model: Optional[str], oai_key: str):
        """Initialize embeddings based on the specified provider."""
        if provider == "openai":
            model_name = model or "text-embedding-3-small"  
            return OpenAIEmbeddings(
                openai_api_key=oai_key,
                model=model_name
            )
        
        elif provider == "huggingface":
            # Default to a good general-purpose model
            model_name = model or "sentence-transformers/all-MiniLM-L6-v2"
            return HuggingFaceEmbeddings(
                model_name=model_name,
                model_kwargs={'device': 'cpu'},  # Use 'cuda' if GPU available
                encode_kwargs={'normalize_embeddings': True}
            )
        
        else:
            raise ValueError(f"Unsupported embedding provider: {provider}")
    
    def get_session_history(self, session_id: str) -> BaseChatMessageHistory:
        """Retrieve or create chat history for a session."""
        if session_id not in self.store:
            self.store[session_id] = ChatMessageHistory()
        return self.store[session_id]
    
    def ask(self, question: str) -> str:
        """
        Ask a question and get an answer based on the article context.
        
        Args:
            question: The user's question
            
        Returns:
            The assistant's response
        """
        try:
            response = self.rag_chain.invoke(
                {"input": question.strip()},
                config={"configurable": {"session_id": self.session_id}},
            )
            return response["answer"]
        
        except Exception as e:
            return f"I encountered an error while processing your question: {str(e)}"
    
    def clear_history(self):
        """Clear the chat history for the current session."""
        if self.session_id in self.store:
            del self.store[self.session_id]
    
    def get_conversation_summary(self) -> str:
        """Get a summary of the current conversation."""
        if self.session_id not in self.store:
            return "No conversation history available."
        
        history = self.store[self.session_id]
        if not history.messages:
            return "No messages in conversation history."
        
        return f"Conversation contains {len(history.messages)} messages."


