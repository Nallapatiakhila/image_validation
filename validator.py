import cv2
import numpy as np
from PIL import Image, ImageStat
import os

class ImageValidator:
    def __init__(self, min_width=112, min_height=112, blur_threshold=100, exposure_low=50, exposure_high=200):
        self.min_width = min_width
        self.min_height = min_height
        self.blur_threshold = blur_threshold  # Lower means more sensitive to blur
        self.exposure_low = exposure_low  # Lower brightness threshold (0-255)
        self.exposure_high = exposure_high  # Upper brightness threshold (0-255)
    
    def validate_image(self, image_path):
        """
        Main validation function that runs all checks on an image
        Returns a dictionary with validation results
        """
        results = {
            'valid': True,
            'errors': [],
            'details': {}
        }
        
        # Check if file exists
        if not os.path.exists(image_path):
            results['valid'] = False
            results['errors'].append("File does not exist")
            return results
        
        try:
            # Open image with PIL for some checks
            pil_img = Image.open(image_path)
            
            # Check dimensions
            dimension_check = self._check_dimensions(pil_img)
            results['details']['dimensions'] = dimension_check
            if not dimension_check['valid']:
                results['valid'] = False
                results['errors'].append(dimension_check['message'])
            
            # Check blur (using OpenCV)
            blur_check = self._check_blur(image_path)
            results['details']['blur'] = blur_check
            if not blur_check['valid']:
                results['valid'] = False
                results['errors'].append(blur_check['message'])
            
            # Check exposure
            exposure_check = self._check_exposure(pil_img)
            results['details']['exposure'] = exposure_check
            if not exposure_check['valid']:
                results['valid'] = False
                results['errors'].append(exposure_check['message'])
                
        except Exception as e:
            results['valid'] = False
            results['errors'].append(f"Error processing image: {str(e)}")
        
        return results
    
    def _check_dimensions(self, pil_img):
        """Check if image meets minimum dimension requirements"""
        width, height = pil_img.size
        valid = width >= self.min_width and height >= self.min_height
        
        return {
            'valid': valid,
            'width': width,
            'height': height,
            'min_width': self.min_width,
            'min_height': self.min_height,
            'message': f"Image dimensions {width}x{height} are insufficient. Minimum required: {self.min_width}x{self.min_height}" if not valid else "Dimensions are sufficient"
        }
    
    def _check_blur(self, image_path):
        """Check if image is too blurry using Laplacian variance method"""
        try:
            image = cv2.imread(image_path)
            if image is None:
                return {
                    'valid': False,
                    'score': 0,
                    'message': "Could not read image for blur detection"
                }
                
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            fm = cv2.Laplacian(gray, cv2.CV_64F).var()
            valid = fm > self.blur_threshold
            
            return {
                'valid': valid,
                'score': fm,
                'threshold': self.blur_threshold,
                'message': f"Image is too blurry (score: {fm:.2f}, threshold: {self.blur_threshold})" if not valid else f"Image is sufficiently sharp (score: {fm:.2f})"
            }
        except Exception as e:
            return {
                'valid': False,
                'score': 0,
                'message': f"Error in blur detection: {str(e)}"
            }
    
    def _check_exposure(self, pil_img):
        """Check if image has proper exposure (not too dark or too bright)"""
        try:
            # Convert to grayscale for brightness analysis
            if pil_img.mode != 'L':
                gray_img = pil_img.convert('L')
            else:
                gray_img = pil_img
            
            stat = ImageStat.Stat(gray_img)
            brightness = stat.mean[0]  # Average brightness
            
            valid = self.exposure_low <= brightness <= self.exposure_high
            
            return {
                'valid': valid,
                'brightness': brightness,
                'low_threshold': self.exposure_low,
                'high_threshold': self.exposure_high,
                'message': f"Image has improper exposure (brightness: {brightness:.2f}, acceptable range: {self.exposure_low}-{self.exposure_high})" if not valid else f"Image has proper exposure (brightness: {brightness:.2f})"
            }
        except Exception as e:
            return {
                'valid': False,
                'brightness': 0,
                'message': f"Error in exposure detection: {str(e)}"
            }

def main():
    """Example usage of the ImageValidator class"""
    validator = ImageValidator()
    
    # Test with a sample image (replace with your image path)
    test_image = "test_images/sample_image.jpg"
    
    if not os.path.exists(test_image):
        print(f"Please create a test image at {test_image} or modify the path")
        return
    
    results = validator.validate_image(test_image)
    
    print(f"Image Validation Results for {test_image}:")
    print(f"Overall Valid: {'Yes' if results['valid'] else 'No'}")
    
    if not results['valid']:
        print("Errors:")
        for error in results['errors']:
            print(f"  - {error}")
    
    print("\nDetailed Results:")
    for check_type, details in results['details'].items():
        print(f"\n{check_type.upper()}:")
        for key, value in details.items():
            if key not in ['valid', 'message']:
                print(f"  {key}: {value}")
        print(f"  Message: {details['message']}")

if __name__ == "__main__":
    main()