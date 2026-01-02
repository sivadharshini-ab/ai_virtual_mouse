def fingers_up(lm_list):
    tips = [4, 8, 12, 16, 20]
    fingers = []

    # Thumb
    if lm_list[tips[0]][1] > lm_list[tips[0] - 1][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for tip in tips[1:]:
        if lm_list[tip][2] < lm_list[tip - 2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

def distance(p1, p2):
    x1, y1 = p1[1], p1[2]
    x2, y2 = p2[1], p2[2]
    return ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
