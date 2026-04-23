# LangChain Project

A Python project demonstrating machine learning with LangChain integration.

## Project Structure

- **data/** - Data storage directory for datasets
- **src/** - Source code for model training and inference
  - `train.py` - Training script
  - `model.py` - Model architecture definition
  - `inference.py` - Inference and prediction logic
- **app/** - Streamlit web application
  - `streamlit_app.py` - Main Streamlit application
- **requirements.txt** - Python dependencies

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Training
```bash
python src/train.py
```

### Running the Streamlit App
```bash
streamlit run app/streamlit_app.py
```

### Making Predictions
```python
from src.inference import load_model, predict
model = load_model("path/to/model")
predictions = predict(model, input_data)
```

## Requirements

See `requirements.txt` for dependencies.

## License

MIT License
