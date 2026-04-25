# AgricAI: Cassava Leaf Disease Detection Web App

![AgricAI App Preview](static/images/app-preview.png)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-000000?logo=flask&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?logo=tensorflow&logoColor=white)
![Status](https://img.shields.io/badge/Status-Prototype-success)
![License](https://img.shields.io/badge/Use-Academic-blue)

An AI-powered agricultural web application for early cassava disease screening and treatment guidance.

## Final Year Project Docs
- [Detailed Report](finalyear.txt)
- [School Template Version](finalyear_school_template.txt)

## Screenshots

| Home — AI Leaf Scanner | About Page | Diseases Page |
|:---:|:---:|:---:|
| ![Home](static/images/app-preview.png) | ![About](static/images/app-preview2.png) | ![Diseases](static/images/app-preview3.png) |

## Why This Project Matters
Cassava is one of the most important food security crops in Africa, but disease outbreaks significantly reduce yield. In many communities, diagnosis depends on delayed expert inspection. AgricAI provides a practical first-level support tool that helps users:

1. Upload cassava leaf images.
2. Receive predicted disease class.
3. Read disease explanation.
4. Get treatment and prevention guidance.

## Key Features
- Web-based interface accessible from browser.
- Upload and prediction pipeline.
- Disease classes with recommendation output.
- Dedicated pages: Home, Categories, About, Prediction, and fallback page.
- Startup script for one-click local run.

## Disease Classes
The application is configured for five classes:

1. Cassava Bacterial Blight
2. Cassava Brown Streak Disease
3. Cassava Green Mottle
4. Cassava Mosaic Disease
5. Healthy

## Current Project State
- Full UI and end-to-end web workflow are working.
- The predictor in `app.py` is currently mocked for demo/UX testing.
- The project structure supports replacing mock logic with real TensorFlow inference.

## Model and Data Notes
- Dataset direction: Kaggle cassava disease classification resources.
- Typical preprocessing: resize to model input shape, normalize pixels to [0, 1], batch inference.
- Model direction used during project work: CropNet/MobileNetV3-based transfer learning approach.

## Tech Stack
- Backend: Python, Flask
- ML stack: TensorFlow CPU, TensorFlow Hub, NumPy
- Frontend: HTML templates, CSS
- Serving options: Flask dev server, Gunicorn

## Project Structure

```text
Cassava-Leaf-Disease-Detection/
	app.py
	cropnet_1.h5
	finalyear.txt
	finalyear_school_template.txt
	README.md
	requirements.txt
	start.bat
	static/
		main.css
		images/
			uploaded/
	templates/
		about.html
		base.html
		categories.html
		false_pred.html
		index.html
		prediction.html
```

## Local Setup

### 1) Create and activate virtual environment

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```powershell
pip install -r requirements.txt
```

### 3) Start application

```powershell
.\start.bat
```

### 4) Open in browser

```text
http://127.0.0.1:5000
```

## Screens and Flow
1. Upload a cassava leaf image on the home page.
2. Submit to run prediction.
3. View disease class, confidence score, and advisory details.
4. Review treatment/prevention recommendations.

## Roadmap
- Integrate deterministic TensorFlow model inference in `app.py`.
- Add stricter file validation and upload size controls.
- Add prediction history and user feedback persistence.
- Add multilingual interface support.
- Add explainable AI overlays for trust and transparency.

## Disclaimer
AgricAI is a decision-support tool and not a replacement for professional agricultural diagnosis. For uncertain or severe outbreaks, consult qualified agricultural extension experts.

