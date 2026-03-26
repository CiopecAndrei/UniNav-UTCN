import re
import random
import pickle
from nltk.classify import NaiveBayesClassifier
from utils.json_loader import load_json
from utils.text_preprocessing import preprocess_text
from utils.logger import logger
from pathlib import Path

intents = load_json('data/intents.json') 
classrooms = load_json('data/classrooms.json')

MODEL_FILE = 'data/naive_bayes_model.pkl'

PATTERN_KEYS = [k for k in classrooms.keys() if 'X' in k]

classifier = None

def get_features(word_list):
    return dict([(word, True) for word in word_list])

def train_model():
    training_data = []
    for intent in intents:
        tag = intent['tag']
        for pattern in intent['patterns']:
            processed_pattern = preprocess_text(pattern) 
            training_data.append((get_features(processed_pattern), tag))

    random.shuffle(training_data)
    classifier_instance = NaiveBayesClassifier.train(training_data)
    
    with open(MODEL_FILE, 'wb') as f:
        pickle.dump(classifier_instance, f)
    
    logger.info(f"model trained and saved to {MODEL_FILE}")
    return classifier_instance

def load_or_train_model():
    global classifier
    try:
        with open(MODEL_FILE, 'rb') as f:
            classifier = pickle.load(f)
        logger.info("model loaded.")
    except FileNotFoundError:
        logger.warning("model not found. Training new model...")
        classifier = train_model()

def classify_intent(processed_input):
    if classifier is None:
        load_or_train_model()
    
    features = get_features(processed_input)
    intent_tag = classifier.classify(features)
    
    input_str = ' '.join(processed_input)
    return intent_tag, extract_entities(input_str)

def extract_entities(input_str):
    entities = {}
    
    room_match = re.search(
        r'('
        r'\b[A-Z]?\d{1,3}[A-Z]?\b' 
        r'|\b\d{1,3}X\b'           
        r'|\b[A-Z]{3,4}\b'         
        r')', 
        input_str, 
        re.IGNORECASE
    )
    
    room = None
    if room_match:
        room = room_match.group(1).upper().strip().replace(' ', '')
    
    if any(word in input_str.lower() for word in ["sport", "swimming", "pool", "natation"]):
         room = "Sport"
         
    if room and room.isdigit() and len(room) >= 3:
        pattern_candidate = room[:-1] + 'X'
        if pattern_candidate in PATTERN_KEYS:
            room = pattern_candidate
            
    if room:
        entities['room'] = room
        
    building_keywords = r'(baritiu|observator|daicoviciu|dorobantilor|splaiul|constructions|central|main building)'
    building_match = re.search(building_keywords, input_str, re.IGNORECASE)
        
    if building_match:
        entities['building'] = building_match.group(0).lower()
        
    return entities

load_or_train_model()