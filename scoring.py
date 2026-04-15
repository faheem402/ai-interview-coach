class InterviewScorer:
    def __init__(self):
        self.frames = 0
        self.good_posture = 0
        self.bad_posture = 0

    def update(self, feedback):
        self.frames += 1

        if "Good posture" in feedback:
            self.good_posture += 1
        else:
            self.bad_posture += 1

    def get_score(self):
        if self.frames == 0:
            return 0

        posture_score = (self.good_posture / self.frames) * 10
        return round(posture_score, 2)