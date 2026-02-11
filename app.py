from flask import Flask, request, jsonify, render_template
import whisper
import os
import subprocess

# Initialize Flask app
app = Flask(__name__)

# Folder to save uploaded files
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load the Whisper model
model = whisper.load_model("base")

# Function to extract audio from video
def extract_audio_from_video(video_path):
    """Extract audio from the uploaded video file using FFmpeg."""
    audio_path = video_path.rsplit('.', 1)[0] + ".mp3"
    try:
        subprocess.run(
            ["ffmpeg", "-i", video_path, audio_path, "-y"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"FFmpeg error: {e}")
    return audio_path

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/transcribe", methods=["POST"])
def transcribe():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    language = request.form.get("language", "en")  

    uploaded_file = request.files["file"]
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    uploaded_file.save(file_path)

    try:
        if file_path.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.flv')):
            audio_path = extract_audio_from_video(file_path)
            result = model.transcribe(audio_path)
            os.remove(audio_path)  
        else:
            result = model.transcribe(file_path)

        transcription = result["text"]
        os.remove(file_path)  

        # Debug print to confirm transcription
        print("Transcription Result:", transcription)

        return jsonify({"transcription": transcription})

    except Exception as e:
        return jsonify({"error": f"Error during transcription: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
