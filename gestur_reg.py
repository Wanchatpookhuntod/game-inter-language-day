import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class Gesture:
    def __init__(self):
        self.model_path = 'gesture_recognizer.task'
        self.base_options = python.BaseOptions(model_asset_path=self.model_path)
        self.options = vision.GestureRecognizerOptions(base_options=self.base_options, num_hands=2)
        self.recognizer = vision.GestureRecognizer.create_from_options(self.options)

    def recognition(self, frame):
        self.rgb_frame = frame[:, :, [2, 1, 0]] #bgr to rgb
        self.mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=self.rgb_frame)

        self.recognition_result = self.recognizer.recognize(self.mp_image)


        gesture_hand = {}
        if self.recognition_result.gestures and self.recognition_result.handedness:
        # วนลูปตามจำนวนมือที่ตรวจพบ
            for i in range(len(self.recognition_result.gestures)):
                hand_side = self.recognition_result.handedness[i][0].category_name
            # ดูว่าทำท่าอะไร
                gesture_name = self.recognition_result.gestures[i][0].category_name

                # --- แยกการทำงานตามข้างของมือ ---

                hand_side = "Left" if hand_side == "Right" else "Right"

                if hand_side == "Left":
                    gesture_hand["Left"] = gesture_name
                    
                elif hand_side == "Right":
                    gesture_hand["Right"] = gesture_name
                else:
                    gesture_hand["Left"] = ""
                    gesture_hand["Right"] = ""

        return gesture_hand

if __name__ == "__mai__":
    