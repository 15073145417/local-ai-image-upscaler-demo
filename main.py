import argparse
from pathlib import Path
from PIL import Image, ImageFilter


def upscale_image(input_path, output_path, scale=4, sharpen=True):
    # Upscale an image locally using Lanczos resampling and optional sharpening.
    img = Image.open(input_path).convert('RGB')
    new_size = (img.width * scale, img.height * scale)
    upscaled = img.resize(new_size, Image.Resampling.LANCZOS)
    if sharpen:
        upscaled = upscaled.filter(
            ImageFilter.UnsharpMask(radius=1.2, percent=120, threshold=3)
        )
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    upscaled.save(out, quality=95)
    print(f'Saved {out} ({upscaled.width}x{upscaled.height})')


def main():
    parser = argparse.ArgumentParser(
        description='Local AI-style image upscaler demo.'
    )
    parser.add_argument('input', help='Input image path')
    parser.add_argument(
        '-o', '--output', default='upscaled.png', help='Output image path'
    )
    parser.add_argument(
        '-s', '--scale', type=int, default=4, choices=[2, 3, 4],
        help='Upscale factor'
    )
    parser.add_argument(
        '--no-sharpen', action='store_true', help='Disable sharpening'
    )
    args = parser.parse_args()
    upscale_image(
        args.input, args.output, args.scale, not args.no_sharpen
    )


if __name__ == '__main__':
    main()
