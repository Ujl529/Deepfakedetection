from flask import Flask, render_template, request, redirect,  url_for, jsonify, send_file
import pickle
import os
import cv2
import dlib
import numpy as np
from face_swap_detector import FaceSwapDetector

model = pickle.load(open('face_swap_detector.pkl', 'rb'))

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


app = Flask(__name__)

@app.route('/')
def man():
    return render_template('authentication.html')

face_swap_detector = FaceSwapDetector()

@app.route('/upload_videos', methods=['POST'])
def upload_videos():
    if 'source_video' not in request.files or 'target_video' not in request.files:
        return jsonify({'error': 'Missing video files'}), 400
    
    # Get uploaded video files
    source_video = request.files['source_video']
    target_video = request.files['target_video']
    
    # Save files temporarily
    source_video_path = os.path.join(UPLOAD_FOLDER, source_video.filename)
    target_video_path = os.path.join(UPLOAD_FOLDER, target_video.filename)
    
    source_video.save(source_video_path)
    target_video.save(target_video_path)
    
    # Set output video path
    output_video_path = os.path.join(UPLOAD_FOLDER, 'output_video.avi')
    
    # Process the videos
    face_swap_detector.process_videos(source_video_path, target_video_path, output_video_path)
    
    # Return the output video as a downloadable file
    return send_file(output_video_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)