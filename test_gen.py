import cv2
import numpy as np

width, height = 640, 480
fps = 30
duration = 2
out_file = 'input/test.mp4'

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(out_file, fourcc, fps, (width, height))

for i in range(fps * duration):
    frame = np.ones((height, width, 3), dtype=np.uint8) * 255 # White background
    
    # Draw a moving or changing circle
    radius = 50
    center_x = int(50 + (width - 100) * (i / (fps * duration)))
    center_y = height // 2
    
    cv2.circle(frame, (center_x, center_y), radius, (0, 0, 255), -1) # Red circle
    
    out.write(frame)

out.release()
print(f"Created {out_file}")
