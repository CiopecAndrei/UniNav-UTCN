# UniNav-UTCN
UniNav UTCN is an intelligent chatbot designed to help students navigate classrooms within the Technical University of Cluj-Napoca (UTCN).
The system uses Natural Language Processing (NLP) techniques to understand user queries and provide accurate location information for classrooms across campus buildings.
# Features
- Intent Recognition using Naive Bayes Classification
- Natural Language Interaction (ask questions like “Where is room 359?”)
- Classroom Navigation with detailed information:
  #Building
  #Floor
  #Room type
  #Directions
- JSON-based data storage for easy updates
- Optional visual guidance (images) for entrances
- Modular architecture (easy to extend)
- User-friendly GUI built with Tkinter

# System Architecture
The application follows a modular design:
*User Input → Preprocessing → Intent Classification → Entity Extraction → Response Generator → GUI*

# Core Components:
- Text Preprocessing
- Lowercasing
- Tokenization
- Stop-word removal
- Stemming
- Intent Classification
- Implemented using Naive Bayes (NLTK)
- Entity Extraction
- REGEX-based detection of classroom IDs (e.g. 359, D22, 30X)
- Response Generator

# Technologies Used
- Python
- NLTK (Natural Language Toolkit)
- Tkinter (GUI)
- JSON (data storage)
- Pickle (model persistence)
- Regular Expressions (Regex)
