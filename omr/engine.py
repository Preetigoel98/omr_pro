import cv2
import numpy as np
from .grid import find_omr_grid

OPTIONS = ["A", "B", "C", "D"]

def detect_answers(thresh):
    grid = find_omr_grid(thresh)
    answers = []

    for i in range(0, len(grid), 4):
        row = grid[i:i+4]
        scores = []

        for (x, y, w, h) in row:
            mask = np.zeros(thresh.shape, dtype="uint8")
            cv2.rectangle(mask, (x,y), (x+w, y+h), 255, -1)
            total = cv2.countNonZero(cv2.bitwise_and(thresh, thresh, mask=mask))
            scores.append(total)

        if len(scores) == 4:
            answers.append(OPTIONS[int(np.argmin(scores))])

    return answers
