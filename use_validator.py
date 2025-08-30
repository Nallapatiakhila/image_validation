from validator import ImageValidator
import os

def main():
    # Create validator with DEFAULT parameters
    default_validator = ImageValidator()
    
    # Create validator with CUSTOM parameters
    custom_validator = ImageValidator(
        min_width=200,           # Minimum width in pixels
        min_height=200,          # Minimum height in pixels
        blur_threshold=150,      # Higher = less sensitive to blur
        exposure_low=70,         # Minimum brightness (0-255)
        exposure_high=180        # Maximum brightness (0-255)
    )
    
    # Test with different images using BOTH validators
    test_images = [
        "test_images/sample_good.jpg",      # Should pass all checks
        "test_images/sample_small.jpg",     # Should fail dimension check
        "test_images/sample_blurry.jpg",    # Should fail blur check
        "test_images/sample_dark.jpg"       # Should fail exposure check
    ]
    
    # Check if test_images directory exists
    if not os.path.exists('test_images'):
        print("❌ test_images directory does not exist!")
        print("Please run 'python download_images.py' first to download test images.")
        return
    
    for image_path in test_images:
        print(f"\n{'='*60}")
        print(f"VALIDATING: {image_path}")
        print('='*60)
        
        # Check if file exists before validating
        if not os.path.exists(image_path):
            print(f"❌ File not found: {image_path}")
            print("Please download the test images first using 'python download_images.py'")
            continue
        
        # Validate with DEFAULT validator
        print("\n1. DEFAULT VALIDATOR RESULTS:")
        results_default = default_validator.validate_image(image_path)
        print_results(results_default)
        
        # Validate with CUSTOM validator
        print("\n2. CUSTOM VALIDATOR RESULTS:")
        results_custom = custom_validator.validate_image(image_path)
        print_results(results_custom)
        
        print("-" * 40)

def print_results(results):
    """Helper function to print validation results"""
    if results['valid']:
        print("   ✓ Image passed all validation checks!")
    else:
        print("   ✗ Image failed validation:")
        for error in results['errors']:
            print(f"     - {error}")
    
    # Show detailed results
    print("\n   Detailed Results:")
    for check_type, details in results['details'].items():
        status = "✓" if details.get('valid', False) else "✗"
        print(f"     {status} {check_type.upper()}: {details['message']}")

if __name__ == "__main__":
    main()