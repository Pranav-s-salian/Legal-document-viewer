# 🏛️ Legal AI - EU AI Act Navigator

> An intelligent RAG-based chatbot designed to help you navigate the complex landscape of EU AI regulations with precision and clarity.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red.svg)](https://streamlit.io)
[![LangChain](https://img.shields.io/badge/LangChain-0.1%2B-green.svg)](https://langchain.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-orange.svg)](https://openai.com)

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Technical Architecture](#technical-architecture)
- [Framework Analysis](#framework-analysis)
- [Installation](#installation)
- [Usage](#usage)

- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

Legal AI is a sophisticated **Retrieval-Augmented Generation (RAG)** system specifically designed to decode the complexities of the **EU Artificial Intelligence Act** (adopted March 13, 2024). This intelligent assistant transforms dense legal documentation into accessible, accurate answers through cutting-edge AI technology.

### Why Legal AI?
- **Complex Legal Language**: EU AI Act contains 180+ pages of intricate legal terminology
- **Time-Saving**: Instant answers instead of hours of document searching
- **Accuracy**: AI-powered understanding of legal context and implications
- **Scalability**: Easily extensible to other legal documents and regulations

## ✨ Features

### 🔍 **Intelligent Document Analysis**
- Deep understanding of legal terminology and context
- Precise extraction of relevant information from 180+ page documents
- Context-aware responses that maintain legal accuracy

### 💬 **Conversational Interface**
- Natural language queries about EU AI regulations
- Multi-turn conversations with context retention
- Professional legal assistant persona

### 🎯 **Specialized Legal Knowledge**
- Expert-level understanding of AI compliance requirements
- Risk categorization explanations (Minimal, Limited, High, Unacceptable)
- Regulatory timeline and implementation guidance

### 🔄 **Real-time Processing**
- Instant responses to complex legal queries
- Dynamic document retrieval based on question context
- Efficient vector similarity search

## 🏗️ Technical Architecture

```mermaid
graph TB
    A[User Query] --> B[Streamlit Frontend]
    B --> C[LangChain Agent]
    C --> D[Query Processing]
    D --> E[ChromaDB Vector Search]
    E --> F[Document Retrieval]
    F --> G[OpenAI GPT-4o]
    G --> H[Context-Aware Response]
    H --> I[User Interface]
    
    J[EU AI Act PDF] --> K[Text Chunking]
    K --> L[OpenAI Embeddings]
    L --> M[ChromaDB Storage]
```

### Core Components

| Component | Technology | Purpose |
|-----------|------------|---------|
| **LLM Engine** | OpenAI GPT-4o | Advanced language understanding & generation |
| **Vector Database** | ChromaDB | Efficient semantic search & document storage |
| **Embeddings** | OpenAI text-embedding-3-small | High-quality text vectorization |
| **Agent Framework** | LangChain | Orchestration & memory management |
| **Frontend** | Streamlit | Interactive web interface |
| **Document Source** | EU AI Act (March 2024) | Official regulatory documentation |

## 📊 Framework Analysis

### Pros & Cons

#### 🟢 **OpenAI GPT-4o**
**Pros:**
- ✅ Exceptional legal language comprehension
- ✅ Consistent, professional responses
- ✅ Strong context retention across conversations
- ✅ Reliable API with high uptime

**Cons:**
- ❌ Usage costs for high-volume applications
- ❌ Dependency on external API
- ❌ Rate limiting considerations

#### 🟢 **ChromaDB**
**Pros:**
- ✅ Fast vector similarity search
- ✅ Lightweight and easy to deploy
- ✅ Excellent Python integration
- ✅ Local storage with persistence

**Cons:**
- ❌ Limited scalability compared to enterprise solutions
- ❌ No built-in distributed computing
- ❌ Basic querying capabilities

#### 🟢 **LangChain**
**Pros:**
- ✅ Rich ecosystem for RAG implementations
- ✅ Built-in memory management
- ✅ Extensive tool integrations
- ✅ Active community and documentation

**Cons:**
- ❌ Can be over-engineered for simple use cases
- ❌ Frequent API changes
- ❌ Learning curve for complex implementations

#### 🟢 **Streamlit**
**Pros:**
- ✅ Rapid prototyping and deployment
- ✅ Python-native development
- ✅ Built-in UI components
- ✅ Easy sharing and collaboration

**Cons:**
- ❌ Limited customization options
- ❌ Not suitable for production-scale applications
- ❌ Basic state management

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- 2GB+ available disk space

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/legal-ai.git
   cd legal-ai
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Option 1: Export directly
   export OPENAI_API_KEY=your_openai_api_key_here
   
   # Option 2: Create .env file
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   ```

4. **Run the application**
   ```bash
   cd app
   streamlit run app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

### Docker Installation (Optional)

```bash
# Build the image
docker build -t legal-ai .

# Run the container
docker run -p 8501:8501 -e OPENAI_API_KEY=your_key legal-ai
```

## 💡 Usage

### Example Queries

**Compliance Questions:**
- "What are the obligations for high-risk AI systems?"
- "Which AI applications are considered unacceptable risk?"
- "What are the penalties for non-compliance with the AI Act?"

**Implementation Guidance:**
- "When does the AI Act come into force?"
- "What documentation is required for AI system deployment?"
- "How should I conduct risk assessments for my AI system?"

**Technical Requirements:**
- "What are the data governance requirements?"
- "How should AI systems ensure transparency?"
- "What testing procedures are mandatory?"


### Screenshots

| Feature | Screenshot |
|---------|------------|
| Main Interface | ![Main](assets/main-interface.png) |
| Query Example | ![Query](assets/query-example.png) |
| Legal Analysis | ![Analysis](assets/legal-analysis.png) |

### Sample Conversation

```
User: What AI systems are prohibited under the EU AI Act?

Legal AI: Under the EU AI Act, several AI systems are classified as 
"unacceptable risk" and are prohibited:

1. **Social Scoring Systems**: AI systems that evaluate or classify 
   people based on social behavior or personal characteristics

2. **Real-time Biometric Identification**: AI systems for real-time 
   remote biometric identification in public spaces (with limited exceptions)

3. **Manipulative AI**: Systems designed to exploit vulnerabilities or 
   use subliminal techniques to distort behavior

4. **Emotion Recognition in Workplaces/Schools**: AI systems that infer 
   emotions in workplace and educational settings

These prohibitions take effect 6 months after the regulation enters into force.
```



## 🔮 Future Enhancements

### Planned Features
- [ ] **Multi-language Support**: German, French, Spanish translations
- [ ] **Document Upload**: Custom legal document analysis
- [ ] **Citation System**: Direct references to specific articles
- [ ] **Export Functionality**: PDF reports and summaries
- [ ] **API Endpoints**: RESTful API for integration
- [ ] **Advanced Analytics**: Usage statistics and query patterns

### Potential Extensions
- **GDPR Compliance Assistant**
- **Digital Services Act Navigator**
- **Cybersecurity Act Helper**
- **Competition Law Advisor**

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Code formatting
black src/ app/
flake8 src/ app/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


<div align="center">
  <b>⭐ If this project helps you navigate EU AI regulations, please give it a star! ⭐</b>
</div>