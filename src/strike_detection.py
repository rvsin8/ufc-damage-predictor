import numpy as np
from collections import deque


def compute_iou(boxA, boxB):
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])

    interArea = max(0, xB - xA) * max(0, yB - yA)

    boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

    if boxAArea + boxBArea - interArea == 0:
        return 0

    return interArea / float(boxAArea + boxBArea - interArea)


class StrikeDetector:
    def __init__(self):
        self.iou_history = deque(maxlen=6)
        self.prev_centerA = None
        self.prev_centerB = None
        self.glow_frames = {"A": 0, "B": 0}

    def detect_strike(self, boxA, boxB, centerA, centerB):

        iou = compute_iou(boxA, boxB)
        self.iou_history.append(iou)

        if len(self.iou_history) < 6:
            self.prev_centerA = centerA
            self.prev_centerB = centerB
            return None, 0

        prev_avg = np.mean(list(self.iou_history)[:3])
        recent_avg = np.mean(list(self.iou_history)[-3:])

        # Slight overlap spike required
        if recent_avg > 0.12 and recent_avg > prev_avg * 1.4:

            velA = np.array(centerA) - np.array(self.prev_centerA)
            velB = np.array(centerB) - np.array(self.prev_centerB)

            dirA = np.array(centerB) - np.array(centerA)
            dirB = np.array(centerA) - np.array(centerB)

            dotA = np.dot(velA, dirA)
            dotB = np.dot(velB, dirB)

            # 🔥 VERY LIGHT DAMAGE SCALING
            damage = min(recent_avg * 6, 1.2)

            if dotA > dotB and dotA > 0:
                self.glow_frames["A"] = 4
                attacker = "A"
            elif dotB > dotA and dotB > 0:
                self.glow_frames["B"] = 4
                attacker = "B"
            else:
                attacker = None
                damage = 0

            self.prev_centerA = centerA
            self.prev_centerB = centerB

            return attacker, damage

        self.prev_centerA = centerA
        self.prev_centerB = centerB

        return None, 0

    def is_glowing(self, fighter):
        if self.glow_frames[fighter] > 0:
            self.glow_frames[fighter] -= 1
            return True
        return False