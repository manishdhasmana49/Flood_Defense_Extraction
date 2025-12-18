import cv2
import numpy as np
from PIL import Image
import torch
import torch.nn as nn
from torchvision import transforms
from scipy import ndimage
from skimage import measure, morphology
import os

class UNet(nn.Module):
    """Simple U-Net architecture for semantic segmentation"""
    def __init__(self, in_channels=3, out_channels=1):
        super(UNet, self).__init__()
        
        # Encoder
        self.enc1 = self.conv_block(in_channels, 64)
        self.enc2 = self.conv_block(64, 128)
        self.enc3 = self.conv_block(128, 256)
        self.enc4 = self.conv_block(256, 512)
        
        # Bottleneck
        self.bottleneck = self.conv_block(512, 1024)
        
        # Decoder
        self.upconv4 = nn.ConvTranspose2d(1024, 512, 2, stride=2)
        self.dec4 = self.conv_block(1024, 512)
        self.upconv3 = nn.ConvTranspose2d(512, 256, 2, stride=2)
        self.dec3 = self.conv_block(512, 256)
        self.upconv2 = nn.ConvTranspose2d(256, 128, 2, stride=2)
        self.dec2 = self.conv_block(256, 128)
        self.upconv1 = nn.ConvTranspose2d(128, 64, 2, stride=2)
        self.dec1 = self.conv_block(128, 64)
        
        self.out = nn.Conv2d(64, out_channels, 1)
        
    def conv_block(self, in_channels, out_channels):
        return nn.Sequential(
            nn.Conv2d(in_channels, out_channels, 3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_channels, out_channels, 3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True)
        )
    
    def forward(self, x):
        # Encoder
        e1 = self.enc1(x)
        e2 = self.enc2(nn.MaxPool2d(2)(e1))
        e3 = self.enc3(nn.MaxPool2d(2)(e2))
        e4 = self.enc4(nn.MaxPool2d(2)(e3))
        
        # Bottleneck
        b = self.bottleneck(nn.MaxPool2d(2)(e4))
        
        # Decoder
        d4 = self.upconv4(b)
        d4 = torch.cat([d4, e4], dim=1)
        d4 = self.dec4(d4)
        
        d3 = self.upconv3(d4)
        d3 = torch.cat([d3, e3], dim=1)
        d3 = self.dec3(d3)
        
        d2 = self.upconv2(d3)
        d2 = torch.cat([d2, e2], dim=1)
        d2 = self.dec2(d2)
        
        d1 = self.upconv1(d2)
        d1 = torch.cat([d1, e1], dim=1)
        d1 = self.dec1(d1)
        
        return torch.sigmoid(self.out(d1))

class ImageProcessor:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.unet_model = None
        self.transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
    def load_unet_model(self):
        """Initialize U-Net model (can be replaced with pre-trained weights)"""
        if self.unet_model is None:
            self.unet_model = UNet().to(self.device)
            self.unet_model.eval()
        return self.unet_model
    
    def segment_structures(self, image_path, model_type='unet'):
        """Segment flood protection structures from satellite image"""
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not load image: {image_path}")
        
        original_size = image.shape[:2]
        
        if model_type == 'unet':
            mask = self._segment_with_unet(image)
        elif model_type == 'sam':
            mask = self._segment_with_sam(image)
        elif model_type == 'hybrid':
            # Combine both approaches
            mask_unet = self._segment_with_unet(image)
            mask_traditional = self._segment_traditional(image)
            mask = np.maximum(mask_unet, mask_traditional)
        else:
            mask = self._segment_traditional(image)
        
        # Resize mask to original size if needed
        if mask.shape[:2] != original_size:
            mask = cv2.resize(mask, (original_size[1], original_size[0]))
        
        return {
            'mask': mask,
            'original_image': image
        }
    
    def _segment_with_unet(self, image):
        """Segment using U-Net model"""
        # For demo purposes, use traditional CV methods
        # In production, load pre-trained U-Net weights
        return self._segment_traditional(image)
    
    def _segment_with_sam(self, image):
        """Segment using SAM (Segment Anything Model)"""
        # Placeholder for SAM integration
        # In production, use facebook/segment-anything
        return self._segment_traditional(image)
    
    def _segment_traditional(self, image):
        """Segment using traditional computer vision techniques"""
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply multiple preprocessing techniques
        # 1. Edge detection for linear structures (levees)
        edges = cv2.Canny(gray, 50, 150)
        
        # 2. Morphological operations to detect elongated structures
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 3))
        morphed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)
        
        # 3. Detect water bodies (darker regions)
        _, water_mask = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)
        water_mask = cv2.morphologyEx(water_mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        
        # 4. Detect elevated structures using gradient
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
        gradient = np.sqrt(sobelx**2 + sobely**2)
        gradient = np.uint8(gradient * 255 / gradient.max())
        _, gradient_mask = cv2.threshold(gradient, 50, 255, cv2.THRESH_BINARY)
        
        # Combine all masks
        combined_mask = cv2.bitwise_or(morphed, gradient_mask)
        combined_mask = cv2.bitwise_and(combined_mask, cv2.bitwise_not(water_mask))
        
        # Clean up the mask
        kernel_clean = np.ones((3, 3), np.uint8)
        mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel_clean)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_clean)
        
        return mask
    
    def extract_structures(self, segmentation_result):
        """Extract individual flood protection structures from segmentation mask"""
        mask = segmentation_result['mask']
        
        # Label connected components
        labeled_mask = measure.label(mask, connectivity=2)
        regions = measure.regionprops(labeled_mask)
        
        structures = []
        for idx, region in enumerate(regions):
            # Filter out small regions
            if region.area < 100:
                continue
            
            # Extract structure properties
            structure = {
                'id': idx + 1,
                'type': self._classify_structure(region),
                'area': float(region.area),
                'perimeter': float(region.perimeter),
                'length': float(max(region.bbox[2] - region.bbox[0], region.bbox[3] - region.bbox[1])),
                'centroid': [float(region.centroid[1]), float(region.centroid[0])],  # [x, y]
                'bbox': [int(x) for x in region.bbox],  # [min_row, min_col, max_row, max_col]
                'coordinates': self._extract_coordinates(region),
                'confidence': float(self._calculate_confidence(region))
            }
            structures.append(structure)
        
        return structures
    
    def _classify_structure(self, region):
        """Classify the type of flood protection structure"""
        # Analyze shape properties
        eccentricity = region.eccentricity
        solidity = region.solidity
        extent = region.extent
        
        # Classification based on geometric properties
        if eccentricity > 0.9 and extent > 0.5:
            return "Levee"
        elif eccentricity > 0.85 and solidity > 0.8:
            return "Dike"
        elif eccentricity > 0.7:
            return "Embankment"
        elif solidity > 0.9 and extent > 0.7:
            return "Flood Wall"
        else:
            return "Flood Protection Structure"
    
    def _extract_coordinates(self, region):
        """Extract coordinates of structure boundary"""
        # Get the contour points
        coords = region.coords
        # Sample points to reduce size (keep every 10th point)
        sampled_coords = coords[::max(1, len(coords) // 50)]
        # Convert to [x, y] format
        return [[float(coord[1]), float(coord[0])] for coord in sampled_coords]
    
    def _calculate_confidence(self, region):
        """Calculate confidence score based on structure characteristics"""
        # Higher confidence for more elongated, solid structures
        eccentricity_score = min(region.eccentricity, 1.0)
        solidity_score = region.solidity
        size_score = min(region.area / 10000, 1.0)  # Normalize by expected size
        
        confidence = (eccentricity_score * 0.4 + solidity_score * 0.4 + size_score * 0.2)
        return min(confidence, 1.0)
    
    def save_visualization(self, original_path, segmentation_result, structures, output_path):
        """Create and save visualization of detected structures"""
        image = segmentation_result['original_image'].copy()
        mask = segmentation_result['mask']
        
        # Create colored overlay
        overlay = image.copy()
        
        # Apply mask overlay
        mask_color = np.zeros_like(image)
        mask_color[mask > 0] = [0, 255, 0]  # Green for detected structures
        overlay = cv2.addWeighted(overlay, 0.7, mask_color, 0.3, 0)
        
        # Draw structure boundaries and labels
        for idx, structure in enumerate(structures):
            bbox = structure['bbox']
            centroid = structure['centroid']
            
            # Draw bounding box
            cv2.rectangle(overlay, 
                         (bbox[1], bbox[0]), 
                         (bbox[3], bbox[2]), 
                         (255, 0, 0), 2)
            
            # Draw centroid
            cv2.circle(overlay, 
                      (int(centroid[0]), int(centroid[1])), 
                      5, (0, 0, 255), -1)
            
            # Add label
            label = f"{idx + 1}: {structure['type']}"
            cv2.putText(overlay, label, 
                       (bbox[1], bbox[0] - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
        
        # Add legend
        legend_height = 100
        legend = np.zeros((legend_height, image.shape[1], 3), dtype=np.uint8)
        cv2.putText(legend, f"Detected {len(structures)} flood protection structure(s)", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(legend, "Green overlay: Detected structures | Blue boxes: Boundaries", 
                   (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        # Combine image and legend
        result = np.vstack([overlay, legend])
        
        # Save result
        cv2.imwrite(output_path, result)
        return output_path
