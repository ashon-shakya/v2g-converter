# v2g-converter

A Python tool to convert MP4 videos into transparent GIFs. It automatically extracts frames, removes the background using AI ([rembg](https://github.com/danielgatis/rembg)), and compiles them into a high-quality GIF with transparency.

## Features

- **Background Removal**: Uses `rembg` (U2Net) to remove backgrounds from every frame.
- **Transparent GIF Creation**: Generates GIFs with proper transparency handling.
- **High Quality**: Uses `imageio` with NeuQuant quantization to minimize color banding.
- **Customizable**: Adjust FPS and scaling to control output size and smoothness.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/ashon-shakya/v2g-converter.git
    cd v2g-converter
    ```

2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

    *Note: This tool requires a Python environment (3.10+ recommended).*

## Usage

Run the `main.py` script with your input video file and desired output path.

```bash
python main.py <input_video_path> <output_gif_path> [options]
```

### Options

- `input`: Path to the input MP4 video file.
- `output`: Path where the output GIF will be saved.
- `--fps`: (Optional) Target frames per second for the GIF. Default is `10`.
- `--scale`: (Optional) Resize factor for frames (0.1 to 1.0). Default is `0.5` (50% of original size).

### Examples

**Basic usage:**
```bash
python main.py videos/my_video.mp4 output/my_animation.gif
```

**High smoothness (15 FPS):**
```bash
python main.py videos/dance.mp4 output/dance.gif --fps 15
```

**Smaller file size (Scale down to 30%):**
```bash
python main.py videos/large_video.mp4 output/small_preview.gif --scale 0.3
```

## How it Works

1.  **Frame Extraction**: Reads the video file using `OpenCV`.
2.  **Preprocessing**: Resizes frames and converts color spaces.
3.  **Background Removal**: Processes each frame through `rembg` to generate a transparent PNG.
4.  **GIF Assembly**: Combines the processed frames into an animated GIF using `imageio` with optimized quantization settings.

## Dependencies

- `opencv-python`
- `rembg`
- `Pillow`
- `numpy`
- `onnxruntime` (or `onnxruntime-gpu` for faster processing if you have a compatible GPU)
- `imageio`
