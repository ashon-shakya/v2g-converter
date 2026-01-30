import cv2
import rembg
from PIL import Image
import numpy as np
import argparse
import os
import io

def process_video(input_path, output_path, fps=10, scale=0.5):
    print(f"Processing {input_path}...")
    
    if not os.path.exists(input_path):
        print(f"Error: Input file {input_path} not found.")
        return

    # Create session for rembg
    session = rembg.new_session()

    cap = cv2.VideoCapture(input_path)
    frames = []
    
    original_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(original_fps / fps) if fps < original_fps else 1
    
    print(f"Original FPS: {original_fps}, Target FPS: {fps}, Interval: {frame_interval}")

    count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if count % frame_interval == 0:
            # Resize for performance and GIF size
            if scale != 1.0:
                width = int(frame.shape[1] * scale)
                height = int(frame.shape[0] * scale)
                frame = cv2.resize(frame, (width, height))
            
            # BGR to RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_im = Image.fromarray(frame_rgb)
            
            # Remove background
            output = rembg.remove(pil_im, session=session)
            frames.append(output)
            print(f"Processed frame {len(frames)}", end='\r')
        
        count += 1
        
    cap.release()
    print(f"\nTotal frames to save: {len(frames)}")

    if frames:
        import imageio
        print(f"Saving GIF to {output_path}...")
        
        # Convert PIL images to numpy arrays
        # imageio expects a list of numpy arrays
        frames_np = [np.array(f) for f in frames]

        # Save using imageio
        # 'GIF-FI' plugin works well. loop=0 means infinite loop.
        # colors=256 ensures max palette usage.
        # disposal=2 is for background restoration (handling transparency)
        imageio.mimsave(
            output_path, 
            frames_np, 
            fps=fps, 
            loop=0, 
            disposal=2,
            quantizer='nq' # Use NeuQuant for better color quantization
        )
        print("Done!")
    else:
        print("No frames extracted.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert MP4 to Transparent GIF")
    parser.add_argument("input", help="Path to input MP4 video")
    parser.add_argument("output", help="Path to output GIF")
    parser.add_argument("--fps", type=int, default=10, help="Target FPS for the GIF")
    parser.add_argument("--scale", type=float, default=0.5, help="Scale factor for resizing frames (0.1 to 1.0)")
    
    args = parser.parse_args()
    
    process_video(args.input, args.output, args.fps, args.scale)
