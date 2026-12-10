from utils.audio_processor import process_input
from core.transcriber import transcribe_all

source="https://youtu.be/jWO6xPTQ2ac?si=3urBgL-ddr080vEK"

chunks = process_input(source)
print(transcribe_all(chunks))