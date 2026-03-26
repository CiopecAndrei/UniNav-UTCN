from utils.json_loader import load_json
from random import choice

intents = load_json('data/intents.json')
classrooms = load_json('data/classrooms.json')
buildings = load_json('data/buildings.json')
responses = load_json('data/responses.json')

def get_building_data(building_id):
    return next((b for b in buildings if b['id'] == building_id), None)

def generate_response(intent_tag, entities):
    if intent_tag == 'greeting':
        return choice(responses['greeting'])
    
    if intent_tag == 'thanks':
        return choice(responses['thanks'])

    
    if intent_tag == 'find_classroom' and 'room' in entities:
        room = entities['room']
        room_data = classrooms.get(room)
        
        if room_data:
            building = get_building_data(room_data['building_id'])
            
            if building:
                address = building['address']
                building_part = room_data.get('building_part', building['name'])
                floor = room_data.get('floor', 'Unknown Floor')
                type_en = room_data.get('type', 'generic room')
                room_directions = room_data.get('directions', '')
                
                image_path = room_data.get('image_path') 
                
                response = (
                    f"The classroom **{room}** is in the **{building_part}** "
                    f"({address}) on the **{floor}**."
                    f" It is a **{type_en}**."
                )
                
                if room_directions and room_directions.lower() != 'unknown':
                    response += f" The entrance is: *{room_directions}*."

                if image_path:
                    response += f"\n[IMAGE_PATH:{image_path}]"
                
                return response
        
        return f"Sorry, I cannot find the details for room **{room}**. Please double-check the room number or format."

    

    return choice(responses['fallback'])