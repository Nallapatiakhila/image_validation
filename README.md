# Image Input Validator

A Python-based tool for validating image quality before processing. This tool checks:

1. **Dimensions**: Ensures image meets minimum size requirements (default: 112x112 pixels)
2. **Blur**: Detects if an image is too blurry using Laplacian variance method
3. **Exposure**: Checks if an image is properly exposed (not too dark or too bright)

## Installation

1. Clone or download this repository
2. Install dependencies: