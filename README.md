# Skin Cancer Detection Web Application

A professional, client-server web application for skin lesion analysis using deep learning. This system uses a pre-trained MobileNetV2 model to classify skin lesions into three categories: **Benign**, **Malignant**, and **Normal**.

## 🎯 Features

- **Professional Medical-Themed UI**: Clean, responsive, and intuitive interface suitable for academic and healthcare demonstrations
- **Real-Time Image Analysis**: Upload skin lesion images and receive instant AI-powered predictions
- **Comprehensive Results**: View prediction results with confidence scores and probability distributions
- **Drag & Drop Support**: Easy image upload with drag-and-drop functionality
- **Image Preview**: Preview uploaded images before analysis
- **Educational Disclaimer**: Clear disclaimer emphasizing educational and academic use only

## 🏗️ Architecture

```
Frontend (HTML/CSS/JavaScript) 
    ↓ HTTP POST Request
Backend (Flask) 
    ↓ Image Preprocessing
TensorFlow Keras Model (MobileNetV2)
    ↓ Inference
JSON Response with Prediction
    ↓
Frontend Display
```

## 📋 Prerequisites

- Python 3.8 or higher
- TensorFlow 2.13 or higher
- Flask 2.3 or higher
- The pre-trained model file: `skin_cancer_mobilenetv2.h5`

## 🚀 Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Place your model file:**
   - Ensure the `skin_cancer_mobilenetv2.h5` file is in the project root directory
   - Alternatively, set the `MODEL_PATH` environment variable to point to your model file location

## 🎮 Usage

1. **Start the Flask server:**
   ```bash
   python app.py
   ```
   Or set a custom port:
   ```bash
   PORT=8080 python app.py
   ```

2. **Access the application:**
   - Open your web browser and navigate to: `http://localhost:5000`
   - The application will be ready to use!

3. **Using the application:**
   - Click "Choose Image" or drag and drop a skin lesion image
   - Click "Analyze Image" to process the image
   - View the results with confidence scores and probability breakdown
   - Review the educational disclaimer at the bottom of the page

## 📁 Project Structure

```
Skin_cancer_website/
│
├── app.py                      # Flask backend server
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── skin_cancer_mobilenetv2.h5  # Pre-trained model (not included)
│
├── templates/
│   └── index.html             # Main HTML template
│
├── static/
│   ├── style.css              # Professional styling
│   └── script.js              # Frontend JavaScript logic
│
└── uploads/                    # Temporary upload directory (auto-created)
```

## ⚙️ Configuration

### Model Path Configuration

By default, the application looks for the model file at `skin_cancer_mobilenetv2.h5` in the root directory.

To use a custom model path, set the `MODEL_PATH` environment variable:

**Windows (PowerShell):**
```powershell
$env:MODEL_PATH="path/to/your/model.h5"
python app.py
```

**Windows (Command Prompt):**
```cmd
set MODEL_PATH=path\to\your\model.h5
python app.py
```

**Linux/Mac:**
```bash
export MODEL_PATH="path/to/your/model.h5"
python app.py
```

### Port Configuration

Default port is `5000`. To use a different port:

```bash
PORT=8080 python app.py
```

## 🔧 API Endpoints

### `GET /`
Returns the main web interface (HTML page).

### `POST /predict`
Accepts image upload and returns prediction results.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: Form data with `image` field containing the image file

**Response (Success):**
```json
{
  "result": "Benign",
  "confidence": 0.95,
  "probabilities": {
    "Benign": 0.95,
    "Malignant": 0.03,
    "Normal": 0.02
  },
  "success": true
}
```

**Response (Error):**
```json
{
  "error": "Error message description"
}
```

### `GET /health`
Health check endpoint to verify server and model status.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

## 📊 Model Information

- **Architecture**: MobileNetV2 (pre-trained)
- **Input Size**: 224x224 pixels
- **Classes**: Benign, Malignant, Normal
- **Preprocessing**: RGB conversion, resizing, normalization (0-1 range)

## ⚠️ Important Disclaimer

**This application is designed for EDUCATIONAL and ACADEMIC PURPOSES ONLY.**

- The AI predictions are **NOT a substitute for professional medical diagnosis**
- Results should **NOT be used** for making medical decisions or as a basis for treatment
- **Always consult** with a qualified healthcare professional or dermatologist for accurate diagnosis
- Intended for research, educational demonstration, and academic project purposes only

## 🛠️ Technologies Used

- **Backend**: Python, Flask, TensorFlow/Keras, OpenCV, NumPy
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Model**: TensorFlow Keras (MobileNetV2 architecture)

## 📝 Notes for Academic Submission

This application is suitable for:
- Final-year engineering project submissions
- Academic demonstrations and presentations
- Viva presentations
- Research and educational purposes

The codebase follows best practices with:
- Clear separation of frontend and backend
- Professional error handling
- Clean, maintainable code structure
- Comprehensive documentation

## 🐛 Troubleshooting

### Model Not Loading
- Ensure the model file `skin_cancer_mobilenetv2.h5` exists in the specified path
- Check file permissions
- Verify the model file is not corrupted
- Check server console for detailed error messages

### Image Upload Issues
- Ensure image format is supported (PNG, JPG, JPEG, GIF, BMP)
- Check file size (maximum 10MB)
- Verify image file is not corrupted

### Port Already in Use
- Change the port using the `PORT` environment variable
- Or stop the process using the existing port

## 📄 License

This project is intended for educational and academic purposes only.

## 👨‍💻 Author

Developed for academic and research purposes.

---

**Remember**: This is an educational tool. For medical concerns, always consult healthcare professionals.

