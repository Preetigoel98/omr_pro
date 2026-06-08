import cv2

def find_omr_grid(thresh):
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    grid = []
    for c in contours:
        x,y,w,h = cv2.boundingRect(c)
        if 20 < w < 60 and 20 < h < 60:
            grid.append((x,y,w,h))

    grid = sorted(grid, key=lambda b: (b[1], b[0]))
    return grid
