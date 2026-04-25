from flask import Flask, render_template, request
# from tensorflow.keras.models import load_model
import numpy as np
# import tensorflow_hub as hub
# from tensorflow.keras.preprocessing import image
import os

app = Flask(__name__)
# model = load_model('cropnet_1.h5', custom_objects={'KerasLayer': hub.KerasLayer})

disease_names = [
    'Cassava Bacterial Blight',
    'Cassava Brown Streak Disease',
    'Cassava Green Mottle',
    'Cassava Mosaic Disease',
    'Healthy'
]

DISEASE_INFO = {
    'Cassava Bacterial Blight': {
        'description': (
            'Cassava Bacterial Blight (CBB) is caused by Xanthomonas axonopodis pv. manihotis. '
            'Symptoms include angular water-soaked leaf spots, wilting, stem cankers, dieback, and gum exudates. '
            'It spreads through infected cuttings, rain splash, and contaminated farm tools, causing severe yield losses.'
        ),
        'treatment': (
            'Remove and destroy infected plant material immediately. '
            'Use certified disease-free cuttings for planting. '
            'Apply copper-based bactericides as preventive treatment. '
            'Practice crop rotation and avoid planting in waterlogged areas. '
            'Disinfect farm tools with bleach solution (1:9 ratio) between uses.'
        ),
        'disease_class': 'disease-danger',
    },
    'Cassava Brown Streak Disease': {
        'description': (
            'Cassava Brown Streak Disease (CBSD) is caused by two viruses: CBSV and UCBSV (family Potyviridae). '
            'Symptoms include yellow-green feathery chlorosis on leaves and characteristic brown corky necrosis inside tubers. '
            'First identified in Tanzania (1936), now widespread across coastal East Africa. Transmitted by whitefly Bemisia tabaci.'
        ),
        'treatment': (
            'Plant resistant or tolerant cassava varieties (e.g., NASE 14, Narocass 1). '
            'Control whitefly vectors using appropriate insecticides or neem-based sprays. '
            'Rogue out and destroy infected plants early to prevent spread. '
            'Use only virus-indexed clean planting material from certified sources. '
            'Avoid moving plant material from infected to uninfected areas.'
        ),
        'disease_class': 'disease-danger',
    },
    'Cassava Green Mottle': {
        'description': (
            'Cassava Green Mottle causes puckering of young leaves with faint to distinct yellow-green mosaic patterns '
            'and twisted leaf margins. Plants usually recover but occasional severe stunting occurs. '
            'Edible roots may be absent or woody when cooked in severe cases. Spreads through infected cuttings.'
        ),
        'treatment': (
            'Source clean, virus-tested planting material from reputable nurseries. '
            'Remove and destroy severely affected plants. '
            'Monitor crops regularly, especially during early growth stages. '
            'Avoid replanting from affected fields without virus testing. '
            'Maintain good field hygiene and weed management to reduce vector habitats.'
        ),
        'disease_class': 'disease-warning',
    },
    'Cassava Mosaic Disease': {
        'description': (
            'Cassava Mosaic Disease (CMD) is the most severe and widespread viral disease limiting cassava production '
            'in Sub-Saharan Africa. Caused by African cassava mosaic begomoviruses. Symptoms include mosaic chlorosis, '
            'mottling, misshapen twisted leaflets, and an overall reduction in plant and tuber size. '
            'Transmitted by whitefly Bemisia tabaci. Annual losses exceed $1–2 billion across Africa.'
        ),
        'treatment': (
            'Plant CMD-resistant or tolerant varieties (e.g., TME 419, IITA TMS). '
            'Eliminate infected plants as soon as symptoms appear (rogue and destroy). '
            'Control Bemisia tabaci whitefly using yellow sticky traps and selective insecticides. '
            'Intercrop with taller plants to reduce whitefly movement. '
            'Never use cuttings from diseased plants — use only certified clean planting material.'
        ),
        'disease_class': 'disease-warning',
    },
    'Healthy': {
        'description': (
            'This cassava leaf appears healthy! No signs of bacterial blight, viral mosaic, brown streak, '
            'or green mottle were detected. Healthy cassava leaves display uniform deep green colouration, '
            'a flat undistorted blade, and no spots, lesions, or chlorosis. '
            'Cassava feeds over 800 million people worldwide — keeping leaves healthy protects food security.'
        ),
        'treatment': (
            'Continue current agronomic practices. '
            'Maintain regular field scouting (weekly) to catch any emerging symptoms early. '
            'Ensure adequate soil nutrition — nitrogen, phosphorus, and potassium balance. '
            'Practice integrated pest management (IPM) to prevent future infections. '
            'Rotate crops and use certified disease-free cuttings for next planting season.'
        ),
        'disease_class': 'disease-healthy',
    },
}

uploaded_folder = "static/images/uploaded"

# Mock function to simulate prediction
def process_predict(image_path, model):
    import random
    pred = random.choice(disease_names)
    pred_probs = round(random.uniform(65, 97), 2)
    return pred, pred_probs


@app.route('/', methods=['GET', 'POST'])
def home_page():
    if request.method == 'POST':
        image_file = request.files['file']
        if image_file:
            filename = image_file.filename
            os.makedirs(uploaded_folder, exist_ok=True)
            file_path = os.path.join(uploaded_folder, filename)
            image_file.save(file_path)
            pred, pred_proba = process_predict(file_path, None)
            if pred_proba > 45:
                info = DISEASE_INFO.get(pred, {})
                return render_template(
                    'prediction.html',
                    prediction=pred,
                    prediction_probability=pred_proba,
                    description=info.get('description', ''),
                    treatment=info.get('treatment', ''),
                    disease_class=info.get('disease_class', ''),
                )
            else:
                return render_template('false_pred.html')
    return render_template("index.html")
@app.route('/Categories')
def categories_page():
    return render_template('categories.html')

@app.route('/About')
def about_page():
    return render_template("about.html")


if __name__ == '__main__':
    app.run()
