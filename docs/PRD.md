# Product Requirements Document (PRD)

**Project:** L17 - Interactive 3D Visualization of Sentence Clusters
**Version:** 3.0
**Status:** Implemented

---

## 1. Project Overview

### 1.1 Project Identity
- **Project Name:** L17 - Interactive 3D Visualization of Sentence Clusters with Full ML Pipeline
- **One-Line Description:** A comprehensive educational tool that guides users through the complete machine learning workflow: interactive data generation, K-Means clustering, KNN classification, and 3D visualization using PCA (NumPy from scratch) and t-SNE (sklearn).

### 1.2 Problem Statement
High-dimensional text data (sentence embeddings) cannot be visualized directly, making it impossible to:
- Understand relationships between sentences intuitively
- Evaluate clustering algorithm quality visually
- Compare dimensionality reduction techniques

### 1.3 Solution
This project provides an end-to-end ML education experience with:
1. **Data Generation** - Create balanced, labeled datasets across 5 domains
2. **Unsupervised Learning** - K-Means clustering with quality metrics
3. **Supervised Learning** - KNN classification with 18 configurations
4. **Dimensionality Reduction** - PCA (from scratch) and t-SNE
5. **Interactive Visualization** - 3D plots with Plotly/Dash

---

## 2. Features

### 2.1 Data Generation
- 5 domains: Sentiment, Emotions, Activities, Nature, Technology
- 3 groups per domain
- User-configurable sentence count (9-1000)
- TF-IDF + SVD vectorization

### 2.2 K-Means Clustering
- k=3 clusters (matching domain groups)
- Quality metrics: Silhouette, Davies-Bouldin, ARI
- Cluster-to-label comparison

### 2.3 KNN Classification
- 3 normalization methods: Z-Score, Min-Max, IQR
- 3 distance metrics: Euclidean, Manhattan, Chebyshev
- k=3 and k=5 configurations
- 18 total configurations tested

### 2.4 PCA (From Scratch)
- Pure NumPy implementation
- Step-by-step: centering, covariance, eigendecomp, projection
- Explained variance reporting

### 2.5 t-SNE (sklearn)
- Adjustable perplexity (5, 30, 100)
- Adjustable learning rate
- KL divergence tracking

### 2.6 Interactive Visualization
- 3D scatter plots with Plotly
- Color by true labels or clusters
- Hover for sentence text
- PCA vs t-SNE comparison view
- Dash web interface with controls

---

## 3. Technical Requirements

### 3.1 Dependencies
- numpy>=1.24.0
- scikit-learn>=1.3.0
- gensim>=4.3.0
- plotly>=5.17.0
- dash>=2.14.0
- pandas>=2.0.0

### 3.2 File Structure
```
L17/
├── main.py                    # Entry point
├── requirements.txt           # Dependencies
├── src/
│   ├── user_interface.py      # User prompts
│   ├── data_generator.py      # Sentence generation
│   ├── vectorizer.py          # TF-IDF vectorization
│   ├── kmeans_clustering.py   # K-Means
│   ├── knn_classifier.py      # KNN
│   ├── pca_complete.py        # PCA pipeline
│   ├── tsne_wrapper.py        # t-SNE
│   ├── visualizer_3d.py       # Plotly plots
│   └── dash_app.py            # Web interface
├── docs/
│   ├── PRD.md                 # This document
│   └── tasks.json             # Implementation tasks
└── results/                   # Output files
```

---

## 4. Success Criteria

### Functional
- [x] User can specify sentence count and domain
- [x] K-Means produces 3 clusters
- [x] KNN accuracy > 60%
- [x] PCA completes in < 10 seconds
- [x] t-SNE completes in < 60 seconds
- [x] 3D plots render correctly

### Quality
- [x] All files ≤ 200 lines
- [x] All functions have type hints
- [x] NumPy vectorization (no loops)

---

## 5. User Workflow

1. Run `python main.py`
2. Enter sentence count (default: 100)
3. Select domain (1-5)
4. Enter test sentence count (default: 10)
5. View pipeline progress
6. Open browser to http://127.0.0.1:8050/
7. Interact with 3D visualizations
8. Export results

---

**Document Version:** 3.0
**Last Updated:** November 2025
