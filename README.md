# L17 - Interactive 3D Visualization of Sentence Clusters

*A comprehensive educational ML pipeline demonstrating dimensionality reduction, clustering, and classification techniques with interactive 3D visualization.*

---

## Abstract

High-dimensional data, such as sentence embeddings, is impossible to visualize directly. This makes it difficult to intuitively understand the relationships between data points and evaluate the quality of clustering algorithms.

This project provides a **complete, hands-on ML pipeline** that:
- Generates domain-specific sentences across 5 different topics
- Vectorizes text using TF-IDF + SVD
- Clusters data using K-Means with quality metrics
- Classifies test data using KNN with **18 different configurations**
- Reduces dimensions using **PCA from scratch** and **t-SNE**
- Visualizes results in an **interactive 3D dashboard**

It bridges the gap between abstract ML mathematics and tangible, visual interpretation - a critical skill for any data scientist or ML practitioner.

---

## Features

### Data Generation & Processing
- **5 Domain Options**: Sentiment, Emotions, Activities, Nature, Technology
- **Template-Based Generation**: 10 templates per group, 3 groups per domain
- **TF-IDF + SVD Vectorization**: Creates 100-dimensional sentence embeddings
- **Configurable Size**: Generate 9-1000 sentences with 3-50 test samples

### Clustering & Classification
- **K-Means Clustering**: With silhouette score, Davies-Bouldin index, and Adjusted Rand Index
- **KNN Classification**: 18 configurations testing:
  - 3 Normalizations: Z-Score, Min-Max, IQR
  - 3 Distance Metrics: Euclidean, Manhattan, Chebyshev
  - 2 K Values: k=3, k=5

### Dimensionality Reduction
- **PCA from Scratch**: Pure NumPy implementation with step-by-step modules
  - Data centering (mean subtraction)
  - Covariance matrix calculation
  - Eigendecomposition
  - Component selection and projection
- **t-SNE with Experiments**: sklearn implementation with perplexity experiments (5, 30, 100)

### Visualization
- **Interactive 3D Scatter Plots**: Rotate, zoom, pan with Plotly
- **Comparison View**: Side-by-side PCA vs t-SNE
- **Color by Labels or Clusters**: Toggle between true labels and K-Means assignments
- **Dash Web Dashboard**: Full interactive controls for all parameters

### Export & Reporting
- **HTML Visualizations**: Standalone interactive plots
- **CSV/JSON Export**: All metrics and results
- **Auto-updating README**: Metrics injected after each run

---

## The Complete ML Pipeline

```
PHASE 1: Configuration
    User selects: sentence count, domain, test count

PHASE 2: Data Generation
    Generate sentences from templates
    Vectorize using TF-IDF + SVD (100 dimensions)

PHASE 3: K-Means Clustering
    Cluster into 3 groups
    Calculate silhouette score
    Calculate Davies-Bouldin index
    Compare to true labels (Adjusted Rand Index)

PHASE 4: KNN Classification
    Generate test sentences
    Run 18 configurations (3x3x2)
    Track accuracy for each configuration

PHASE 5: PCA Dimensionality Reduction
    Step 1: Center data (subtract mean)
    Step 2: Calculate covariance matrix
    Step 3: Eigendecomposition
    Step 4: Select top 3 components
    Project data to 3D

PHASE 6: t-SNE Experiments
    Run with perplexity = 5
    Run with perplexity = 30
    Run with perplexity = 100
    Compare KL divergence and cluster separation

PHASE 7: Create Visualizations
    PCA 3D scatter plot
    t-SNE 3D scatter plot
    Comparison view

PHASE 8: Export Results
    Save metrics to JSON
    Save KNN accuracy to CSV/HTML
    Update README with latest metrics

PHASE 9: Launch Dashboard
    Start Dash app at http://127.0.0.1:8050
```

---

## Installation

### Prerequisites
- Python 3.10 or higher
- 4GB RAM minimum
- 500MB free storage

### Step 1: Clone or Download
```bash
cd /path/to/your/projects
git clone https://github.com/yourusername/L17-3D-Visualization.git
cd L17-3D-Visualization
```

### Step 2: Create Virtual Environment

**Using UV (recommended - 10-100x faster):**
```bash
# Install UV first
curl -LsSf https://astral.sh/uv/install.sh | sh  # Linux/Mac
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"  # Windows

# Create and activate
uv venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install -r requirements.txt
```

**Using pip:**
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

### Step 3: Run the Pipeline
```bash
python main.py
```

---

## Usage

### Running the Pipeline

```bash
python main.py
```

You'll be prompted for:
1. **Number of sentences** (9-1000, default: 90)
2. **Domain** (1-5: Sentiment, Emotions, Activities, Nature, Technology)
3. **Number of test sentences** (3-50, default: 15)

### Example Session

```
============================================================
  L17 - Interactive 3D Visualization Pipeline
============================================================

==================================================
PHASE 1: Configuration
==================================================
Enter number of sentences to generate (9-1000, default=90): 150

Available domains:
  1. Sentiment (positive, negative, neutral)
  2. Emotions (happy, sad, angry)
  3. Activities (sports, cooking, reading)
  4. Nature (weather, animals, plants)
  5. Technology (programming, hardware, internet)

Select domain (1-5, default=1): 2
Enter number of test sentences (3-50, default=15): 20

==================================================
PHASE 2: Data Generation
==================================================
Generating 150 sentences for domain: Emotions...
Generated 150 sentences across 3 groups
Vectorizing sentences...
Vectors shape: (150, 100)

==================================================
PHASE 3: K-Means Clustering
==================================================
Running K-Means clustering (k=3)...
Silhouette Score: 0.2847
Adjusted Rand Index: 0.6523

... (continues through all 9 phases)

==================================================
PHASE 9: Launching Interactive Dashboard
==================================================
Starting Dash application...
Navigate to http://127.0.0.1:8050/ in your browser
Press Ctrl+C to stop the server
```

### Dashboard Controls

Once the dashboard is running at `http://127.0.0.1:8050/`:

- **Algorithm Toggle**: Switch between PCA and t-SNE views
- **Color By**: Toggle between true labels and K-Means clusters
- **Perplexity Slider**: Adjust t-SNE perplexity (5-100)
- **Learning Rate Slider**: Adjust t-SNE learning rate (50-500)
- **Apply Changes**: Re-run t-SNE with new parameters
- **Show Comparison**: View PCA and t-SNE side-by-side

---

## Project Structure

```
L17/
|-- main.py                      # Main entry point - runs complete pipeline
|-- requirements.txt             # Python dependencies
|-- .gitignore                   # Git ignore patterns
|-- README.md                    # This documentation
|
|-- src/                         # Source code modules
|   |-- user_interface.py        # User prompts and input validation
|   |-- data_generator.py        # Template-based sentence generation
|   |-- vectorizer.py            # TF-IDF + SVD vectorization
|   |-- data_validator.py        # Data validation and storage
|   |
|   |-- kmeans_clustering.py     # K-Means implementation
|   |-- clustering_metrics.py    # Silhouette, Davies-Bouldin, etc.
|   |-- cluster_analyzer.py      # Cluster quality analysis
|   |
|   |-- test_generator.py        # Test sentence generation
|   |-- normalizers.py           # Z-Score, Min-Max, IQR normalization
|   |-- distance_metrics.py      # Euclidean, Manhattan, Chebyshev
|   |-- knn_classifier.py        # KNN with 18 configurations
|   |
|   |-- pca_step1_centering.py   # PCA Step 1: Data centering
|   |-- pca_step2_covariance.py  # PCA Step 2: Covariance matrix
|   |-- pca_step3_eigendecomp.py # PCA Step 3: Eigendecomposition
|   |-- pca_step4_projection.py  # PCA Step 4: Projection
|   |-- pca_complete.py          # Complete PCA pipeline
|   |
|   |-- tsne_wrapper.py          # t-SNE sklearn wrapper
|   |-- tsne_experiments.py      # Perplexity experiments
|   |-- tsne_metrics.py          # t-SNE quality metrics
|   |
|   |-- visualizer_3d.py         # 3D Plotly visualization
|   |-- comparison_visualizer.py # PCA vs t-SNE comparison
|   |-- dash_app.py              # Interactive Dash web application
|   |
|   |-- results_table_generator.py # Results tables
|   |-- export_manager.py        # JSON/CSV/HTML export
|   |-- metrics_aggregator.py    # Metrics collection
|   |-- readme_updater.py        # Auto README updates
|
|-- docs/                        # Documentation
|   |-- PRD.md                   # Project requirements document
|   |-- tasks.json               # Implementation task breakdown
|   |-- GITHUB_UPLOAD.md         # GitHub upload instructions
|
|-- results/                     # Generated outputs (created on first run)
    |-- pca_visualization.html   # Interactive PCA plot
    |-- tsne_visualization_p30.html  # Interactive t-SNE plot
    |-- comparison_view.html     # Side-by-side comparison
    |-- performance_metrics.json # All pipeline metrics
    |-- knn_accuracy.csv         # KNN results table
    |-- knn_accuracy.html        # KNN results (formatted)
    |-- pipeline_results.json    # Complete pipeline data
```

---

## Educational Concepts

### 1. PCA from Scratch

This project implements PCA without using sklearn's PCA class, teaching the fundamental steps:

```python
# Step 1: Center the data
centered_data = X - np.mean(X, axis=0)

# Step 2: Calculate covariance matrix
cov_matrix = np.dot(centered_data.T, centered_data) / (n_samples - 1)

# Step 3: Eigendecomposition
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# Step 4: Sort by eigenvalue (descending)
sorted_indices = np.argsort(eigenvalues)[::-1]
top_components = eigenvectors[:, sorted_indices[:3]]

# Step 5: Project data
reduced_data = np.dot(centered_data, top_components)
```

**Why this matters**: Understanding each step helps you debug issues, choose appropriate preprocessing, and know when PCA is the right tool.

### 2. t-SNE Perplexity

Perplexity controls the balance between local and global structure:

| Perplexity | Effect |
|------------|--------|
| 5 (low) | Many small, tight clusters - focuses on immediate neighbors |
| 30 (medium) | Balanced view - recommended starting point |
| 100 (high) | Larger, merged clusters - considers more global structure |

**Analogy**: Imagine you're at a party. Low perplexity = only talking to your 2 closest friends. High perplexity = trying to listen to everyone. The sweet spot lets you have meaningful conversations with a small group.

### 3. KNN Configuration Impact

The project tests 18 different KNN configurations to show how choices affect accuracy:

| Component | Options | Purpose |
|-----------|---------|---------|
| Normalization | Z-Score, Min-Max, IQR | Scale features appropriately |
| Distance | Euclidean, Manhattan, Chebyshev | Measure similarity differently |
| K value | 3, 5 | Number of neighbors to consider |

**Key Insight**: There's no "best" configuration - it depends on your data!

### 4. Clustering Quality Metrics

Understanding what makes a "good" clustering:

| Metric | Range | Interpretation |
|--------|-------|----------------|
| Silhouette Score | -1 to 1 | How similar points are to their own cluster vs others (higher = better) |
| Davies-Bouldin Index | 0 to infinity | Ratio of within-cluster to between-cluster distances (lower = better) |
| Adjusted Rand Index | 0 to 1 | Agreement between predicted and true labels (higher = better) |

### 5. Distance Metrics Explained

```
Given points A = [1, 2] and B = [4, 6]:

Euclidean: sqrt((4-1)^2 + (6-2)^2) = sqrt(9 + 16) = 5.0
           "Straight line distance" - most common

Manhattan: |4-1| + |6-2| = 3 + 4 = 7
           "City block distance" - good for grid-like data

Chebyshev: max(|4-1|, |6-2|) = max(3, 4) = 4
           "Chessboard distance" - only considers largest difference
```

### 6. Normalization Methods

```
Given values: [10, 20, 30, 40, 50]

Z-Score: (x - mean) / std
         Result: [-1.41, -0.71, 0, 0.71, 1.41]
         Use when: Data is normally distributed

Min-Max: (x - min) / (max - min)
         Result: [0, 0.25, 0.5, 0.75, 1]
         Use when: You need bounded values [0, 1]

IQR: (x - median) / IQR
     Result: [-1, -0.5, 0, 0.5, 1]
     Use when: Data has outliers (more robust)
```

---

## Example Results

### KNN Configuration Comparison

After running with 150 sentences from the Emotions domain:

```
Running KNN with all configurations...
--------------------------------------------------
  zscore   + euclidean  (k=3): 85.0%
  zscore   + euclidean  (k=5): 80.0%
  zscore   + manhattan  (k=3): 85.0%
  zscore   + manhattan  (k=5): 85.0%
  zscore   + chebyshev  (k=3): 75.0%
  zscore   + chebyshev  (k=5): 70.0%
  minmax   + euclidean  (k=3): 80.0%
  minmax   + euclidean  (k=5): 85.0%
  ...
--------------------------------------------------
Best: zscore_manhattan_k5 with 85.0%
```

### PCA Explained Variance

```
PCA completed in 0.0234 seconds
Explained variance: ['42.3%', '28.7%', '12.1%'] = 83.1% total
```

### t-SNE Quality Report

```
t-SNE QUALITY REPORT
========================================

KL Divergence: 0.8234
  Assessment: Good - acceptable neighborhood preservation

Silhouette Score: 0.4521
  (Range: -1 to 1, higher is better)

Separation Ratio: 2.34
  (Values > 2 indicate well-separated clusters)
```

---

## Troubleshooting

### "ModuleNotFoundError"
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### "Port 8050 already in use"
```bash
# Kill the existing process or use a different port
# Edit src/dash_app.py to change the port
```

### "Memory Error with large datasets"
- Reduce the number of sentences (start with 90-150)
- Close other applications
- t-SNE is memory-intensive; consider using smaller perplexity values

### Plots not displaying
- Ensure you have a modern web browser
- Check that the `results/` folder was created
- Try opening the HTML files directly in your browser

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| numpy | >=1.24.0 | Array operations, PCA from scratch |
| scikit-learn | >=1.3.0 | t-SNE, TF-IDF, metrics |
| plotly | >=5.17.0 | Interactive 3D plots |
| dash | >=2.14.0 | Web dashboard |
| pandas | >=2.0.0 | Data tables |
| gensim | >=4.3.0 | Text processing utilities |
| kaleido | >=0.2.1 | Static image export |

---

## Applications & Use Cases

### 1. Academic Research
A university researcher analyzing survey responses can visualize thousands of text answers in 3D, color-coded by pre-defined topics, to validate if semantic structure matches hypotheses.

### 2. Customer Feedback Analysis
A product manager can feed review embeddings into this tool to visualize clusters of feedback (bugs, feature requests, positive feedback) and explore nuances within each group.

### 3. Educational Demonstration
An instructor can demonstrate PCA vs t-SNE live in class, showing how PCA preserves global variance while t-SNE reveals finer local structures with different perplexity values.

### 4. Model Evaluation
Track changes in a model's understanding of language over time by visualizing embeddings from different training epochs.

---

## References

1. Maaten, L. van der, & Hinton, G. (2008). *Visualizing Data using t-SNE*. Journal of Machine Learning Research, 9, 2579-2605.
2. Jolliffe, I.T. (2002). *Principal Component Analysis*. Springer.
3. Cover, T. & Hart, P. (1967). *Nearest neighbor pattern classification*. IEEE Transactions on Information Theory.

---

## License

This project is open source and available for educational use.

---

## Version History

**Version 2.0.0** (Current)
- Complete ML pipeline with 9 phases
- PCA implemented from scratch (4 step modules)
- KNN with 18 configurations
- t-SNE perplexity experiments
- Interactive Dash dashboard
- Comprehensive metrics and export

**Version 1.0.0**
- Initial release with basic visualization

---

<!-- METRICS_START -->
## Latest Run Metrics

*Metrics will be automatically updated after running the pipeline.*

<!-- METRICS_END -->

---

*Built for learning - understanding ML through visualization*



<!-- RESULTS_START -->

## Latest Results (Auto-Generated)

**Last Updated:** 2025-11-23 14:31:23

### Visualizations

#### PCA Visualization (True Labels)
![PCA Visualization](results/graphs/pca_visualization.png)

#### t-SNE Visualization (True Labels)
![t-SNE Visualization](results/graphs/tsne_visualization_p30.png)


### Dataset Information
- **Total Sentences:** 798
- **Domain:** Nature
- **Groups:** Animals, Flowers, Trees
- **Test Sentences:** 48
- **Vector Dimensions:** 100

### Performance Metrics

| Algorithm | Time | Quality Metric |
|-----------|------|----------------|
| PCA | 0.0209s | Explained: 0.1056 |
| t-SNE (p=30) | 15.9901s | KL: 0.03 |

### Clustering Quality
- **Silhouette Score:** 0.07079999893903732
- **Adjusted Rand Index:** 0.061

### KNN Classification
- **Best Configuration:** minmax_euclidean_k3
- **Best Accuracy:** 1.0


### Classification Accuracy (KNN)

| Configuration | k=3 | k=5 |
|---------------|-----|-----|
| zscore_euclidean | 81.2% | 72.9% |
| zscore_manhattan | 95.8% | 87.5% |
| zscore_chebyshev | 60.4% | 64.6% |
| minmax_euclidean | 100.0% | 100.0% |
| minmax_manhattan | 95.8% | 91.7% |
| minmax_chebyshev | 95.8% | 91.7% |
| iqr_euclidean | 72.9% | 70.8% |
| iqr_manhattan | 77.1% | 72.9% |
| iqr_chebyshev | 85.4% | 79.2% |


<!-- RESULTS_END -->
