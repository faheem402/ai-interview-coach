from scoring import InterviewScorer
import cv2
import mediapipe as mp
import av

mp_face_mesh = mp.solutions.face_mesh

class VideoProcessor:
    def __init__(self):
        self.face_mesh = mp_face_mesh.FaceMesh()
        self.frame_count = 0
        self.scorer = InterviewScorer()

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        img = cv2.resize(img, (640, 480))

        self.frame_count += 1

        
        if self.frame_count % 2 != 0:
            return av.VideoFrame.from_ndarray(img, format="bgr24")

        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb)

        feedback = "Good posture 👍"

        if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:
                    nose = face_landmarks.landmark[1]
                    left_eye = face_landmarks.landmark[33]
                    right_eye = face_landmarks.landmark[263]
                
                # Head position
                if nose.y > 0.6:
                    feedback = "Look up at camera 👀"
                    
                elif nose.y < 0.3:
                    feedback = "Don't tilt too high"
                    

                # Eye alignment check (simple)
                eye_diff = abs(left_eye.x - right_eye.x)

                if eye_diff < 0.02:
                    feedback = "Look straight (eye contact) 👁️"
                    
        self.scorer.update(feedback)
       
        cv2.putText(
            img,
            feedback,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        return av.VideoFrame.from_ndarray(img, format="bgr24")