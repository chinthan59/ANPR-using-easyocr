# Kannada Vehicle Number Plate Detection System

🚘 A specialized Streamlit application for detecting and recognizing **Kannada vehicle registration numbers** from license plate images.

## Features

✨ **Core Features:**
- 🔍 Automatic number plate detection from images
- 📝 OCR recognition in **Kannada** only
- 📊 Confidence scoring for detected text
- 🎥 Image upload support for detection

## Supported Language

**Kannada** (ಕನ್ನಡ) - Indian state language of Karnataka

## Indian Number Plate Format

### Standard Format:
```
XX DD AA XXXX
XX-DD-AA-XXXX (with hyphens)
```

Where:
- **XX** (2 letters) = State Code (e.g., DL for Delhi, MH for Maharashtra)
- **DD** (1-2 digits) = District Code
- **AA** (2 letters) = Series
- **XXXX** (4 digits) = Registration Number

### Example:
- **DL-01-AB-1234** → Delhi, District 01, Series AB, Number 1234
- **MH-02-CD-5678** → Maharashtra, District 02, Series CD, Number 5678

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd ANPR-MultiLang
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   **First time setup might take 5-10 minutes** as it downloads:
   - PyTorch and torchvision
   - EasyOCR models for all supported languages
   - OpenCV and other dependencies

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

5. **Access the app:**
   The application will open in your default browser at `http://localhost:8501`

## Usage

### Basic Steps:

1. **Upload an Image:**
   - Click "Upload Image" and select a JPEG, PNG, or BMP image of a vehicle number plate
   - OR use the camera to capture a photo directly

2. **View Results:**
   - The app will automatically detect the number plate
   - OCR text extraction happens for all supported languages
   - Results show detected text with confidence scores

3. **Check Validation:**
   - Each detected plate is validated against Indian registration format
   - ✅ Green box indicates valid format
   - ❌ Red box indicates invalid format with reason

4. **Language Comparison:**
   - Results are shown for all languages so you can compare accuracy
   - English typically provides the most reliable results

## Project Structure

```
ANPR-MultiLang/
├── app.py                 # Main Streamlit application
├── utils.py              # OCR, detection, and validation utilities
├── requirements.txt      # Python package dependencies
└── README.md            # Documentation (this file)
```

## Technical Details

### Libraries Used:

| Library | Purpose |
|---------|---------|
| **Streamlit** | Web UI framework |
| **EasyOCR** | Multi-language text recognition |
| **OpenCV** | Image processing and plate detection |
| **PyTorch** | Deep learning backend for EasyOCR |
| **NumPy** | Numerical computations |
| **Pillow** | Image handling |

### How It Works:

1. **Image Preprocessing:**
   - Convert to grayscale
   - Apply histogram equalization
   - Use bilateral filtering to reduce noise

2. **Plate Detection:**
   - Apply threshold and morphological operations
   - Find contours and filter by aspect ratio (typical: 3:1 to 5:1)
   - Extract the largest valid region as the number plate

3. **Text Recognition:**
   - Use EasyOCR readers for each language
   - Extract text with confidence scores
   - Clean and normalize the output

4. **Validation:**
   - Check format against Indian registration patterns
   - Support for various plate formats
   - Return validation status and details

## Validation Patterns

The app validates against these Indian number plate patterns:

1. **Standard:** `XX##AA####` (e.g., DL01AB1234)
2. **Variant:** `XX##A[A]####` (e.g., DL01AB1234)
3. **Temporary:** `XXX####` (e.g., ABC1234)

## Performance Tips

1. **Image Quality:**
   - Use clear, well-lit images for best results
   - Ensure the number plate is not tilted at extreme angles
   - Avoid reflections or shadows on the plate

2. **Language Selection:**
   - English detection is most reliable
   - If English fails, try regional language results
   - Regional languages work best for bilingual plates

3. **Confidence Scores:**
   - Look for confidence > 0.8 for reliable results
   - Lower confidence may indicate poor image quality

## Troubleshooting

### Issue: Models take too long to load
- **Solution:** This is normal for the first run. Models are cached after loading, so subsequent runs will be faster.

### Issue: OCR accuracy is poor
- **Solution:** 
  - Ensure the number plate is clearly visible
  - Improve lighting conditions
  - Avoid extreme angles or distortions
  - Try uploading a higher resolution image

### Issue: Validation shows invalid when format looks correct
- **Solution:**
  - Ensure you're reading the plate correctly
  - Look for missing or unclear characters
  - Check if it's a temporary plate (yellow plate) format

### Issue: Memory error
- **Solution:**
  - Close other applications
  - Restart the Streamlit app
  - Use the `--logger.level=error` flag to reduce logging

## State Codes Reference

### Popular State Codes:

| Code | State |
|------|-------|
| DL | Delhi |
| MH | Maharashtra |
| KA | Karnataka |
| TN | Tamil Nadu |
| UP | Uttar Pradesh |
| GJ | Gujarat |
| WB | West Bengal |
| HR | Haryana |
| RJ | Rajasthan |
| KL | Kerala |

## API and Integration

The `utils.py` file provides functions that can be used in other projects:

```python
from utils import detect_plate_with_ocr, validate_plate_structure

# Detect and recognize
plates, coords = detect_plate_with_ocr(cv2_image)

# Validate
result = validate_plate_structure(text)
```

## Future Enhancements

- [ ] Add support for vehicle make/model detection
- [ ] Implement database storage for detected plates
- [ ] Add analytics dashboard
- [ ] Support for other Indian regional scripts
- [ ] Real-time video stream processing
- [ ] Mobile app version
- [ ] Export results to PDF/Excel

## License

This project is released for educational and personal use.

## Credits

- **EasyOCR** - Multi-language OCR library (https://github.com/JaidedAI/EasyOCR)
- **Streamlit** - Web app framework (https://streamlit.io)
- **OpenCV** - Computer vision library (https://opencv.org)

## Support

For issues, questions, or suggestions, please refer to the README documentation or check the in-app help sections.

---

**Last Updated:** February 2026
**Version:** 1.0.0
**Status:** Production Ready ✅
