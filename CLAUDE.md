# CLAUDE.md - AI Assistant Guide for vscom Repository

## Repository Overview

**Repository Name:** vscom
**Primary Language:** Python
**Domain:** Computer Vision / Image Processing
**Purpose:** Educational project demonstrating morphological operations for detecting T-shaped letters in circuit board images using geodesic reconstruction.

## Project Structure

```
vscom/
├── circuito.py           # Main script for T-letter detection
├── circuito.jpg          # Input image (circuit board - not tracked)
├── marcadores.png        # Output: erosion markers (generated)
├── letras_T_reconstruidas.png  # Output: reconstructed T letters (generated)
├── resultado_completo.png      # Output: visualization grid (generated)
└── CLAUDE.md             # This file
```

## Codebase Architecture

### Main Components

#### `circuito.py`
The single-file application that implements T-letter detection using morphological operations:

1. **Image Loading & Preprocessing** (lines 19-31)
   - Loads image using OpenCV
   - Converts to grayscale
   - Applies Otsu's threshold for binarization
   - Auto-inverts if needed (ensures letters are white on black)

2. **Structuring Element Definition** (lines 33-40)
   - Creates a 5x4 T-shaped kernel for morphological operations
   - Pattern matches the characteristic shape of letter 'T'

3. **Marker Creation via Erosion** (lines 42-48)
   - Erodes binary image with T-shaped element
   - Produces markers only where complete T shapes exist
   - Saves intermediate result as `marcadores.png`

4. **Geodesic Reconstruction** (lines 50-68)
   - Implements conditional geodesic dilation
   - Iteratively dilates markers until convergence
   - Uses original binary image as limiting mask
   - Prevents false positives by constraining growth

5. **Visualization & Output** (lines 70-100)
   - Creates 2x2 subplot grid showing processing stages
   - Saves individual output images
   - Displays results using matplotlib

## Technology Stack

### Required Dependencies

```python
import cv2              # OpenCV - image processing and morphological operations
import numpy as np      # NumPy - array operations and mathematical functions
import matplotlib.pyplot as plt  # Matplotlib - visualization and plotting
```

### Installation

```bash
pip install opencv-python numpy matplotlib
```

Or create `requirements.txt`:
```
opencv-python>=4.0.0
numpy>=1.19.0
matplotlib>=3.3.0
```

## Development Workflow

### Running the Application

```bash
# Ensure input image exists
# Make sure circuito.jpg is in the same directory

# Run the script
python circuito.py
```

### Expected Outputs

1. **Console Output:**
   ```
   Processamento concluído!
   Arquivos salvos:
     - marcadores.png (item a)
     - letras_T_reconstruidas.png (item b)
     - resultado_completo.png (visualização completa)
   ```

2. **File Outputs:**
   - `marcadores.png` - Binary image showing erosion markers
   - `letras_T_reconstruidas.png` - Final T-letter detections
   - `resultado_completo.png` - 4-panel visualization

3. **Display Window:**
   - Interactive matplotlib window with all processing stages

### Git Workflow

**Current Branch:** `claude/claude-md-mikhs05e6cltfg9j-017HCqRpCd47LRBiTu9nkdR9`

#### Branch Naming Convention
- Feature branches use prefix: `claude/`
- Must end with matching session ID
- Example: `claude/feature-name-<session-id>`

#### Commit Guidelines
- Use descriptive commit messages in Portuguese or English
- Reference exercise/class numbers when applicable
- Example: "Add Aula 03 - T-letter detection exercise"

#### Push Commands
```bash
# Always use -u flag for first push
git push -u origin claude/claude-md-mikhs05e6cltfg9j-017HCqRpCd47LRBiTu9nkdR9

# Retry logic: up to 4 retries with exponential backoff (2s, 4s, 8s, 16s) on network errors
```

## Key Conventions & Standards

### Code Style

1. **Language:** Portuguese for comments and docstrings (academic context)
2. **Function Names:** Use snake_case (e.g., `encontrar_letras_t`)
3. **Documentation:** Clear docstrings explaining the algorithm steps
4. **Comments:** Inline comments for algorithm clarification

### Image Processing Conventions

1. **Binary Images:**
   - Object pixels (letters) = WHITE (255)
   - Background = BLACK (0)
   - Auto-inversion ensures correct polarity

2. **Morphological Operations:**
   - Use OpenCV functions: `cv2.erode()`, `cv2.dilate()`
   - Custom structuring elements as NumPy arrays
   - Standard elements via `cv2.getStructuringElement()`

3. **File Naming:**
   - Input: descriptive names (e.g., `circuito.jpg`)
   - Output: descriptive names indicating content (e.g., `marcadores.png`, `letras_T_reconstruidas.png`)

### Algorithm Implementation

The geodesic reconstruction algorithm follows this pattern:
```python
# Initialize reconstruction with markers
reconstrucao = marcadores.copy()
reconstrucao_anterior = np.zeros_like(reconstrucao)

# Iterate until convergence
while not np.array_equal(reconstrucao, reconstrucao_anterior):
    reconstrucao_anterior = reconstrucao.copy()
    reconstrucao = cv2.dilate(reconstrucao, elemento_dil, iterations=1)
    reconstrucao = cv2.bitwise_and(reconstrucao, img_bw)  # Geodesic constraint
```

## AI Assistant Guidelines

### When Working with This Codebase

1. **Understanding Context:**
   - This is educational/academic code (Aula 03 = Class 03)
   - Prioritize clarity and explanation over optimization
   - Comments and documentation are in Portuguese
   - Algorithm correctness is paramount

2. **Making Changes:**
   - Preserve the educational structure and comments
   - Test with the expected input image (`circuito.jpg`)
   - Ensure outputs are generated correctly
   - Maintain visualization quality

3. **Adding Features:**
   - Consider creating separate functions for new algorithms
   - Keep the main function focused on the T-letter detection
   - Add comprehensive docstrings in Portuguese
   - Update visualization if adding new processing steps

4. **Debugging:**
   - Check if `circuito.jpg` exists before running
   - Verify binary image polarity (use `np.mean()` check)
   - Validate structuring element shape
   - Monitor convergence in geodesic reconstruction

5. **Dependencies:**
   - Assume OpenCV, NumPy, and Matplotlib are available
   - Don't add unnecessary dependencies
   - Use standard OpenCV functions when possible

6. **File Operations:**
   - Generated files overwrite existing ones
   - Ensure write permissions in working directory
   - Handle file I/O errors gracefully

### Common Tasks

#### Adding a New Detection Algorithm
```python
def encontrar_letras_x():
    """
    Describe the new algorithm here
    """
    # Follow same structure:
    # 1. Load and preprocess
    # 2. Create structuring element
    # 3. Create markers
    # 4. Reconstruct
    # 5. Visualize
    pass
```

#### Modifying Structuring Elements
```python
# T-shaped element (current)
elemento_T = np.array([
    [1, 1, 1, 1, 1],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0]
], dtype=np.uint8)

# Always use dtype=np.uint8 for binary elements
```

#### Adjusting Visualization
```python
# Current: 2x2 grid
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# For more stages, adjust grid size:
fig, axes = plt.subplots(2, 3, figsize=(15, 10))  # 2 rows, 3 columns
```

### Testing Checklist

- [ ] Input image (`circuito.jpg`) exists
- [ ] Script runs without errors
- [ ] All three output images are generated
- [ ] Matplotlib window displays correctly
- [ ] T-letters are correctly identified (visual inspection)
- [ ] Console output shows completion message

### Security Considerations

- This is educational code with no security concerns
- File operations are local only
- No network operations
- No user input validation needed (hardcoded paths)
- Safe to analyze and modify

## Academic Context

**Exercise:** Aula 03 (Class 03)
**Topic:** Morphological Operations and Geodesic Reconstruction
**Learning Objectives:**
- Understanding morphological erosion and dilation
- Implementing geodesic reconstruction
- Applying conditional operations for shape detection
- Creating custom structuring elements

**Key Concepts Demonstrated:**
1. **Erosion:** Reduces objects, keeps only pixels matching structuring element
2. **Dilation:** Expands objects
3. **Geodesic Reconstruction:** Constrained dilation using a mask image
4. **Markers:** Seed points for reconstruction (created by erosion)

## Troubleshooting

### Common Issues

1. **File Not Found Error:**
   ```
   Error: circuito.jpg not found
   Solution: Ensure input image is in the working directory
   ```

2. **Import Errors:**
   ```
   ModuleNotFoundError: No module named 'cv2'
   Solution: Install dependencies with pip install opencv-python numpy matplotlib
   ```

3. **No T-letters Detected:**
   - Check structuring element size (may need adjustment)
   - Verify binary image polarity (letters should be white)
   - Adjust threshold method if needed

4. **Visualization Not Showing:**
   - Ensure matplotlib backend is configured
   - Check if running in headless environment
   - Use `plt.savefig()` output as fallback

## Performance Considerations

- **Image Size:** Algorithm scales with image dimensions
- **Convergence:** Geodesic reconstruction may take many iterations for large objects
- **Memory:** Stores multiple full-size image copies in memory
- **Optimization:** Educational code prioritizes clarity over performance

## Future Extensions

Potential improvements (maintain educational focus):

1. **Command-line Arguments:** Accept image path as argument
2. **Multiple Structuring Elements:** Detect different letter shapes
3. **Batch Processing:** Process multiple images
4. **Parameter Tuning:** Expose threshold and element size as parameters
5. **Error Handling:** Add try-except blocks for file operations
6. **Metrics:** Calculate detection accuracy if ground truth available

## Related Resources

- **OpenCV Documentation:** https://docs.opencv.org/
- **Morphological Operations:** https://docs.opencv.org/4.x/d9/d61/tutorial_py_morphological_ops.html
- **Geodesic Reconstruction:** Mathematical Morphology textbooks
- **NumPy Array Operations:** https://numpy.org/doc/

## Version History

- **Initial Commit (dc7ee88):** Add files via upload
  - Added `circuito.py` with complete T-letter detection implementation
  - Exercise from Aula 03

---

**Last Updated:** 2025-11-29
**Maintained By:** AI Assistant (Claude)
**Repository Owner:** Lharden/vscom
