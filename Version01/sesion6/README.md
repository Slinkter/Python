# Sesión 6 — Machine Learning Supervisado, No Supervisado y Redes Neuronales

Clasificación, clustering, SVM, clasificación de texto con Naive Bayes, comparación de ensambles y redes neuronales MLP usando `scikit-learn` en Python 3.12.

## Notebooks

1. [`PythonClassification.ipynb`](PythonClassification.ipynb): KNN, Árboles de Decisión, Random Forest y Naive Bayes con `Pipeline` + `train_test_split` estratificado (`../sesion5/Cities.csv`, `../sesion5/Players.csv`).
2. [`PythonClustering.ipynb`](PythonClustering.ipynb): K-Means con `Pipeline(StandardScaler(), KMeans(random_state=42))`.
3. [`scikit-learn-svm.ipynb`](scikit-learn-svm.ipynb) (atribución original a Jake VanderPlas): márgenes SVM, kernels e interactividad con `ipywidgets`.
4. [`Chapter 2 - Supervised Learning - Text Classification with Naive Bayes.ipynb`](Chapter%202%20-%20Supervised%20Learning%20-%20Text%20Classification%20with%20Naive%20Bayes.ipynb): `MultinomialNB`, `CountVectorizer`/`HashingVectorizer`/`TfidfVectorizer` y lista de `data/stopwords_en.txt`.
5. [`ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb`](ML-CSCE-685-Performance-Comparison-of-Ensemble-Learning-On-Different-UCI-ML-Datasets.ipynb): Bagging, AdaBoost y Random Forest sobre Wine, Breast Cancer (`sklearn.datasets`), `data/pima_diabetes.csv` y `data/german_credit.csv`.
6. [`Neural-Networks-with-TensorFlow.ipynb`](Neural-Networks-with-TensorFlow.ipynb): reescrito con `scikit-learn` (`MLPRegressor`, `MLPClassifier`, `Pipeline`) sustituyendo `tensorflow` 0.x/1.x y `tflearn` (abandonada), usando `load_digits()`.

## Datos (`data/`) y dependencia de red opcional

- `data/stopwords_en.txt` (318 palabras), `data/german_credit.csv` (1,000 × 25), `data/pima_diabetes.csv` (768 × 9); origen, licencias y SHA-256 documentados en [`data/FUENTES.md`](data/FUENTES.md).
- `Chapter 2` usa `fetch_20newsgroups` (descarga ~14 MB la primera vez, con respaldo sintético offline en `try/except`).
