import sys
import whisper

# Load the Whisper model
model = whisper.load_model("base")

# Get the file path from the command line arguments
file_path = sys.argv[1]

# Transcribe the audio file
result = model.transcribe(file_path)
transcription = result["text"]

# Print the transcription result
print(transcription)
