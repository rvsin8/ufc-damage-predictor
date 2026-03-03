import cv2
import argparse
import numpy as np
from ultralytics import YOLO

from damage_model import FighterState
from strike_detection import StrikeDetector
from dashboard_renderer import render_dashboard
from predictor import compute_win_probability


def get_skin_signature(frame, box):
    x1, y1, x2, y2 = map(int, box)
    crop = frame[y1:y2, x1:x2]

    if crop.size == 0:
        return None

    h = crop.shape[0]
    torso = crop[int(h * 0.2):int(h * 0.6), :]
    return np.mean(torso.reshape(-1, 3), axis=0)


def color_distance(c1, c2):
    return np.linalg.norm(c1 - c2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    cap = cv2.VideoCapture(args.video)
    if not cap.isOpened():
        raise RuntimeError("Could not open video")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    writer = cv2.VideoWriter(
        args.out,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (W, H)
    )

    model = YOLO("yolov8n.pt")

    fighterA = FighterState("Fighter A")
    fighterB = FighterState("Fighter B")

    strike_detector = StrikeDetector()

    skinA = None
    skinB = None
    frame_count = 0

    print("Processing fight...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        results = model.track(frame, persist=True, conf=0.4)
        r = results[0]

        fighters = []

        if r.boxes is not None and r.boxes.id is not None:
            for box, cls, tid in zip(r.boxes.xyxy, r.boxes.cls, r.boxes.id):

                if int(cls.item()) != 0:
                    continue

                x1, y1, x2, y2 = box.tolist()
                height = y2 - y1

                if height < H * 0.6:
                    continue

                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2

                fighters.append((tid.item(), (cx, cy), (x1, y1, x2, y2)))

        if len(fighters) == 2:

            if frame_count < 30:
                fighters = sorted(fighters, key=lambda x: x[1][0])
                skinA = get_skin_signature(frame, fighters[0][2])
                skinB = get_skin_signature(frame, fighters[1][2])
            else:
                reassigned = []
                for f in fighters:
                    sig = get_skin_signature(frame, f[2])
                    if sig is None:
                        continue
                    dA = color_distance(sig, skinA)
                    dB = color_distance(sig, skinB)
                    if dA < dB:
                        reassigned.insert(0, f)
                    else:
                        reassigned.append(f)
                if len(reassigned) == 2:
                    fighters = reassigned

            fA, fB = fighters
            idA, centerA, boxA = fA
            idB, centerB, boxB = fB

            attacker, dmg = strike_detector.detect_strike(
                boxA, boxB, centerA, centerB
            )

            if attacker == "A":
                fighterB.apply_damage(dmg)
                fighterA.land_strike()
            elif attacker == "B":
                fighterA.apply_damage(dmg)
                fighterB.land_strike()

            # Glow logic
            colorA = (0, 255, 255) if strike_detector.is_glowing("A") else (0, 0, 255)
            colorB = (0, 255, 255) if strike_detector.is_glowing("B") else (255, 0, 0)

            x1, y1, x2, y2 = map(int, boxA)
            cv2.rectangle(frame, (x1, y1), (x2, y2), colorA, 3)

            x1, y1, x2, y2 = map(int, boxB)
            cv2.rectangle(frame, (x1, y1), (x2, y2), colorB, 3)

        # Always render dashboard
        win_prob_A = compute_win_probability(fighterA, fighterB)
        render_dashboard(frame, fighterA, fighterB, win_prob_A)

        writer.write(frame)

    cap.release()
    writer.release()
    print(f"Saved output to {args.out}")


if __name__ == "__main__":
    main()