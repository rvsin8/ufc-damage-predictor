import cv2


def draw_health_bar(frame, x, y, health, color):
    width = 300
    height = 25

    cv2.rectangle(frame, (x, y), (x + width, y + height), (40, 40, 40), -1)

    filled = int(width * (health / 100))
    cv2.rectangle(frame, (x, y), (x + filled, y + height), color, -1)

    cv2.rectangle(frame, (x, y), (x + width, y + height), (255, 255, 255), 2)


def render_dashboard(frame, fighterA, fighterB, win_prob_A):

    # Fighter A (Red)
    draw_health_bar(frame, 40, 40, fighterA.health, (0, 0, 255))
    cv2.putText(frame, f"{fighterA.name}  HP: {fighterA.health:.0f}",
                (40, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    # Fighter B (Blue)
    draw_health_bar(frame, 40, 110, fighterB.health, (255, 0, 0))
    cv2.putText(frame, f"{fighterB.name}  HP: {fighterB.health:.0f}",
                (40, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.putText(frame, f"Win Prob A: {win_prob_A:.1f}%",
                (40, 170), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)