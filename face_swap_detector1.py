import cv2
import dlib
import numpy as np
import pickle

class FaceSwapDetector:
    def __init__(self):
        # Initialize the face detector and predictor
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor(r'E:\vineet\Vineet\shape_predictor_68_face_landmarks.dat')

    def get_landmarks(self, image):
        faces = self.detector(image, 1)
        if len(faces) == 0:
            return None
        return np.array([[p.x, p.y] for p in self.predictor(image, faces[0]).parts()], dtype=np.float32)
    
    def get_face_mask(self, landmarks, image_shape):
        mask = np.zeros(image_shape[:2], dtype=np.uint8)
        hull = cv2.convexHull(landmarks.astype(np.int32))
        cv2.fillConvexPoly(mask, hull, 255)
        mask_area = cv2.countNonZero(mask)
        return mask, mask_area
    
    def face_swap(self, src_face, dst_face):
        src_landmarks = self.get_landmarks(src_face)
        dst_landmarks = self.get_landmarks(dst_face)
        
        if src_landmarks is None or dst_landmarks is None:
            return None, 0
        
        H, _ = cv2.findHomography(src_landmarks, dst_landmarks)
        warped_src_face = cv2.warpPerspective(src_face, H, (dst_face.shape[1], dst_face.shape[0]))
        
        mask, mask_area = self.get_face_mask(dst_landmarks, dst_face.shape)
        dst_face[mask == 255] = warped_src_face[mask == 255]
        
        return dst_face, mask_area

    def process_videos(self, source_video_path, target_video_path, output_video_path='output_video.avi'):
        source_video = cv2.VideoCapture(source_video_path)
        target_video = cv2.VideoCapture(target_video_path)
        
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        output_video = cv2.VideoWriter(output_video_path, fourcc, 30.0, 
                                       (int(target_video.get(cv2.CAP_PROP_FRAME_WIDTH)), 
                                        int(target_video.get(cv2.CAP_PROP_FRAME_HEIGHT))))
        
        while target_video.isOpened() and source_video.isOpened():
            ret_src, src_frame = source_video.read()
            ret_dst, dst_frame = target_video.read()
            
            if not ret_src or not ret_dst:
                break
            
            swapped_face, mask_area = self.face_swap(src_frame, dst_frame)
            
            if swapped_face is not None:
                frame_area = dst_frame.shape[0] * dst_frame.shape[1]
                percentage_change = (mask_area / frame_area) * 100
                
                cv2.putText(swapped_face, f'Face Swap Area: {percentage_change:.2f}%', 
                            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
                
                output_video.write(swapped_face)
            else:
                output_video.write(dst_frame)
        
        source_video.release()
        target_video.release()
        output_video.release()

    def run(self):
        # Get user input for the video paths
        source_video_path = input("Enter the path to the source video: ")
        target_video_path = input("Enter the path to the target video: ")
        output_video_path = input("Enter the path to save the output video (or press enter to use 'output_video.avi'): ")
        
        if output_video_path.strip() == '':
            output_video_path = 'output_video.avi'

        # Process the videos
        self.process_videos(source_video_path, target_video_path, output_video_path)

# Step 3: Serialize the Class Instance to a .pkl File
face_swap_detector = FaceSwapDetector()

with open('face_swap_detector.pkl', 'wb') as file:
    pickle.dump(face_swap_detector, file)

# Run the face swap detector to take user input and process videos
face_swap_detector.run()
