# Product Requirements Document (PRD)

**Version:** 3.0  
**Status:** Ready for Implementation  
**Created:** November 2025  
**Environment:** WSL (Ubuntu on Windows), UV Virtual Environment  
**Prerequisite:** Continues workflow from L16 Project (K-Means and KNN Text Classification)

---

## 1. Project Overview

### 1.1 Project Identity
- **Project Name:** L17 - Interactive 3D Visualization of Sentence Clusters with Full ML Pipeline
- **One-Line Description:** A comprehensive educational tool that guides users through the complete machine learning workflow: interactive data generation by domain, K-Means clustering, KNN classification, and 3D visualization using PCA (NumPy from scratch) and t-SNE (sklearn), with comparative analysis and interactive controls.

### 1.2 Problem Statement
High-dimensional text data (sentence embeddings with hundreds of dimensions) cannot be visualized directly, making it impossible to:
- Intuitively understand relationships between sentences
- Evaluate clustering algorithm quality visually
- Compare how different dimensionality reduction techniques preserve data structure
- See the impact of different ML algorithm parameters on results

### 1.3 Why This Matters
This project provides an end-to-end machine learning education experience, bridging:
1. **Data Generation** → Understanding how to create balanced, labeled datasets
2. **Unsupervised Learning (K-Means)** → Discovering natural groupings in data
3. **Supervised Learning (KNN)** → Classification based on learned patterns
4. **Dimensionality Reduction** → Visualizing high-dimensional results in 3D
5. **Algorithm Comparison** → Understanding trade-offs between PCA (linear) and t-SNE (non-linear)

This complete pipeline is essential for any data scientist or ML practitioner, and this interactive tool makes abstract concepts tangible and visual.

---

## 2. Target Users & Applications

### 2.1 Primary Users
- **AI/ML Students (15+ years):** Learning machine learning fundamentals through hands-on experimentation
- **Data Science Instructors:** Teaching dimensionality reduction, clustering, and classification concepts
- **NLP Practitioners:** Exploring semantic structure of text embeddings
- **Portfolio Builders:** Demonstrating comprehensive ML skills

### 2.2 Real-World Use Cases

#### Use Case 1: Customer Feedback Analysis
**Who:** Product manager at an e-commerce company  
**Scenario:** After a product launch, the PM has 5,000 customer reviews and needs to understand sentiment distribution.

**Workflow in L17:**
1. Generate synthetic reviews across 3 sentiment groups (Positive/Neutral/Negative)
2. Run K-Means to automatically discover sentiment clusters
3. Use KNN to classify new incoming reviews
4. Visualize all reviews in 3D to spot outliers and validate clustering quality
5. Compare PCA vs t-SNE to see which better separates sentiment groups

**Benefit:** Instead of reading thousands of reviews, instantly see sentiment patterns and identify areas needing attention.

#### Use Case 2: Academic Research Survey Analysis
**Who:** University researcher analyzing qualitative survey responses  
**Scenario:** Researcher has 2,000 open-ended survey responses about remote work experiences.

**Workflow in L17:**
1. Generate domain-specific sentences (e.g., Happy/Sad/Neutral about work)
2. Apply K-Means to discover natural response themes
3. Use KNN to categorize new survey responses automatically
4. Visualize to validate if responses truly cluster by emotion or if there's more nuance
5. Adjust t-SNE perplexity to reveal hidden sub-groups within main themes

**Benefit:** Rapid thematic analysis with visual validation, saving weeks of manual coding.

#### Use Case 3: Educational ML Course Demonstration
**Who:** Machine learning course instructor  
**Scenario:** Teaching a class about unsupervised vs supervised learning and dimensionality reduction.

**Workflow in L17:**
1. Live demo: Ask students to choose a domain (Animals/Flowers/ProgrammingLanguages)
2. Generate balanced dataset in real-time
3. Show K-Means discovering 3 natural groups
4. Demonstrate KNN classifying new examples
5. Toggle between PCA and t-SNE visualizations, adjusting parameters live
6. Students see immediate visual impact of perplexity changes

**Benefit:** Interactive, visual learning that makes abstract algorithms concrete and memorable.

#### Use Case 4: Model Debugging & Validation
**Who:** ML engineer debugging a text classification model  
**Scenario:** Classification model performs poorly, need to understand why.

**Workflow in L17:**
1. Load sentence embeddings from production model
2. Visualize how the model sees the data in 3D space
3. Identify if clusters overlap (explaining misclassifications)
4. Compare true labels vs K-Means clusters vs KNN predictions
5. Use visualization to find which sentences are "edge cases"

**Benefit:** Visual debugging reveals issues that numerical metrics miss.

#### Use Case 5: Content Recommendation System Development
**Who:** Data scientist building a content recommendation engine  
**Scenario:** Need to group similar articles/products for recommendations.

**Workflow in L17:**
1. Generate embeddings for content items across categories
2. Use K-Means to discover natural content groups
3. Validate groupings visually in 3D
4. Tune KNN parameters for classification accuracy
5. Export optimal parameters for production system

**Benefit:** Visual validation of grouping quality before deploying to production.

---

## 3. Functional Requirements

### 3.1 Complete User Workflow (Preserving L16 Experience)

#### Phase 1: Interactive Data Generation
**User Interaction:**
```
Welcome to L17 - 3D Sentence Cluster Visualization!

Step 1: Dataset Generation
--------------------------
How many sentences would you like to generate?
(Minimum: 9, Default: 100, Maximum: 1000)
Your choice: [USER INPUT]

Step 2: Choose Domain
---------------------
Select a sentence domain:
1. Sentiment Analysis (Positive / Negative / Neutral)
2. Emotions (Happy / Sad / Angry)
3. Activities (Sports / Music / Reading)
4. Nature (Animals / Flowers / Trees)
5. Technology (ProgrammingLanguages / WebFrameworks / Databases)

Your choice (1-5): [USER INPUT]
```

**System Behavior:**
- Generate exactly N sentences (user-specified count)
- Split equally across 3 groups within chosen domain
- Each sentence is semantically relevant to its group
- Store: sentences (text), true_labels (ground truth), sentence_vectors (embeddings)

#### Phase 2: Unsupervised Learning (K-Means Clustering)
**Automatic Execution:**
```
Step 3: K-Means Clustering
--------------------------
Running K-Means with k=3 clusters...
✓ Clustering complete in 0.23 seconds
✓ Cluster assignments saved

Cluster Quality Metrics:
- Silhouette Score: 0.67
- Inertia: 1234.56
- Iterations to convergence: 8
```

**System Behavior:**
- Run K-Means with k=3 (matching the 3 domain groups)
- Store cluster assignments for each sentence
- Calculate and display clustering quality metrics
- Compare clusters to true labels (how well did K-Means discover the intended groups?)

#### Phase 3: Test Data Generation & KNN Classification
**User Interaction:**
```
Step 4: Generate Test Sentences
-------------------------------
How many test sentences for classification?
(Minimum: 3, Default: 10, Maximum: 50)
Your choice: [USER INPUT]

Generating test sentences for domain: [SELECTED DOMAIN]...
✓ Test sentences generated
```

**Automatic KNN Execution:**
```
Step 5: KNN Classification
--------------------------
Running KNN with multiple configurations...

Normalization Methods: Z-Score, Min-Max, IQR
Distance Metrics: Euclidean (L2), Manhattan (L1), Chebyshev (L∞)
k values: 3, 5

✓ Classification complete
✓ Results table generated
✓ Accuracy metrics calculated
```

**System Behavior:**
- Generate test sentences from same domain
- Apply all 3 normalization methods: Z-Score, Min-Max, IQR-based
- Test all 3 distance metrics: Euclidean L2, Manhattan L1, Chebyshev L∞
- Run KNN for k=3 and k=5
- Classify against BOTH:
  - True categories (supervised)
  - K-Means clusters (semi-supervised)
- Generate comprehensive results table showing all combinations

#### Phase 4: 3D Visualization & Analysis
**Automatic Execution:**
```
Step 6: Dimensionality Reduction & Visualization
-----------------------------------------------
Reducing dimensions for visualization...

PCA (Principal Component Analysis):
✓ From-scratch NumPy implementation
✓ Reduced to 3D in 0.004 seconds
✓ Explained variance: [36%, 28%, 9%] = 73% total

t-SNE (t-Distributed Stochastic Neighbor Embedding):
✓ Using sklearn implementation
✓ Reduced to 3D in 4.7 seconds
✓ Iterations: 1000
✓ KL divergence: 0.89

✓ Interactive 3D visualizations ready
✓ Opening in browser...
```

**Interactive Controls Available:**
1. **Algorithm Toggle:** Switch between PCA and t-SNE views
2. **Coloring Options:** Color by True Labels, K-Means Clusters, or KNN Predictions
3. **t-SNE Parameters:**
   - Perplexity slider: 5 to 100 (default: 30)
   - Learning rate slider: 50 to 1000 (default: 200)
   - "Recalculate" button to apply new parameters
4. **3D Navigation:** Rotate, zoom, pan with mouse
5. **Point Inspection:** Hover to see full sentence text + all labels
6. **Export Options:** Save current view as image or HTML

### 3.2 Core Features (Detailed)

#### Feature 1: Intelligent Data Generation
- **Balanced Dataset:** Always N/3 sentences per group (handles rounding)
- **Semantic Quality:** Sentences must be clearly representative of their group
- **Vectorization:** Use Word2Vec or sentence transformers for embeddings
- **Validation:** Check that vectors have sufficient variance within and between groups

#### Feature 2: From-Scratch PCA Implementation
**Mathematical Steps (Following PCA t-SNE BOOK.pdf):**
1. Center the data (subtract mean)
2. Calculate covariance matrix using NumPy
3. Compute eigenvalues and eigenvectors
4. Sort eigenvectors by eigenvalue magnitude (descending)
5. Select top 3 eigenvectors (components)
6. Project data onto these 3 components
7. Calculate explained variance ratio

**Requirements:**
- Pure NumPy implementation (NO sklearn.decomposition.PCA)
- All matrix operations vectorized (no Python loops)
- Must complete in <10 seconds for 1000 sentences
- Output explained variance for each component

#### Feature 3: t-SNE Implementation with Parameter Control
**Using sklearn.manifold.TSNE:**
- 3D output (n_components=3)
- Adjustable parameters:
  - Perplexity: 5-100 (affects local vs global structure balance)
  - Learning rate: 50-1000 (affects convergence speed)
  - n_iter: 1000 (sufficient for convergence)
- Track and display: iterations, time, final KL divergence

**Parameter Explanation (User-Friendly):**
- **Perplexity:** "How many neighbors should each point consider? Low=focus on very local patterns, High=consider broader structure. Like choosing whether to look at your street or your whole city."
- **Learning rate:** "How fast should the algorithm adjust positions? Low=slow but careful, High=fast but might overshoot. Like driving speed."

#### Feature 4: Interactive 3D Visualization (Plotly)
**Visual Encoding:**
- **Color:** Represents group/cluster/prediction
  - True Labels: Red, Blue, Green
  - K-Means Clusters: Orange, Purple, Cyan
  - KNN Predictions: Pink, Yellow, Teal
- **Shape/Marker:** Different for each group (circles, squares, diamonds)
- **Size:** Uniform (all points same size for fairness)
- **Transparency:** Slightly transparent to see overlapping points

**Hover Information:**
```
Sentence: "I love playing soccer on weekends"
True Label: Sports
K-Means Cluster: Cluster 0
KNN Prediction (k=3): Sports
KNN Prediction (k=5): Sports
Coordinates: (0.34, -0.56, 0.12)
```

**Interactive Features:**
- Rotate: Click and drag
- Zoom: Scroll wheel
- Pan: Right-click and drag
- Reset view: Double-click
- Toggle legend: Click legend items to hide/show groups

#### Feature 5: Comprehensive Results Table
**Columns:**
- Sentence ID
- Sentence Text (truncated to 50 chars with "...")
- True Category
- K-Means Cluster ID
- KNN Classification (k=3, True Categories)
- KNN Classification (k=3, K-Means Clusters)
- KNN Classification (k=5, True Categories)
- KNN Classification (k=5, K-Means Clusters)
- Normalization Used
- Distance Metric Used
- Confidence Score (if available)

**Export Options:**
- CSV file
- HTML table
- Excel file
- JSON format

#### Feature 6: Performance Metrics & Comparison
**Metrics Tracked:**
| Metric | PCA | t-SNE (Low Perp) | t-SNE (High Perp) |
|--------|-----|------------------|-------------------|
| Execution Time | ~0.004s | ~4.5s | ~4.8s |
| Explained Variance | 73% | N/A | N/A |
| KL Divergence | N/A | 0.89 | 0.65 |
| Visual Separation | Poor | Medium | Excellent |
| Cluster Overlap | High | Medium | Low |
| Best For | Quick overview | Local structure | Global + Local |

### 3.3 Input Requirements

#### Data Sources
**Option 1: From L16 Project** (if available)
- File: `l16_results.pkl` or `l16_results.json`
- Contains: sentences, vectors, true_labels, kmeans_labels

**Option 2: Fresh Generation** (default)
- User provides: sentence count, domain choice
- System generates: all data from scratch

#### Expected Data Structure
```python
{
    'sentences': List[str],              # Original sentence texts
    'sentence_vectors': np.ndarray,       # Shape: (n_sentences, n_dims)
    'true_labels': List[str],            # Ground truth categories
    'kmeans_labels': List[int],          # Cluster IDs from K-Means
    'knn_results': {                     # KNN classification results
        'k3_true': List[str],
        'k3_clusters': List[int],
        'k5_true': List[str],
        'k5_clusters': List[int]
    },
    'test_sentences': List[str],         # Test data
    'test_vectors': np.ndarray,
    'test_predictions': {...}
}
```

#### Input Validation
- Sentence count: 9 ≤ N ≤ 1000
- Domain choice: 1-5 (valid selection)
- Test sentence count: 3 ≤ K ≤ 50
- All vectors must have same dimensionality
- No NaN or infinite values in vectors
- Sentences must not be empty strings

### 3.4 Output Requirements

#### Primary Outputs
1. **Interactive HTML Visualizations**
   - `results/pca_visualization.html` (PCA 3D plot)
   - `results/tsne_visualization_default.html` (t-SNE with default params)
   - `results/tsne_visualization_low_perp.html` (Low perplexity)
   - `results/tsne_visualization_high_perp.html` (High perplexity)
   - `results/comparison_view.html` (Side-by-side PCA vs t-SNE)

2. **Data Files**
   - `results/pca_coordinates.npy` (3D coordinates after PCA)
   - `results/tsne_coordinates_p30.npy` (t-SNE with perplexity=30)
   - `results/tsne_coordinates_p5.npy` (Low perplexity)
   - `results/tsne_coordinates_p100.npy` (High perplexity)
   - `results/full_dataset.pkl` (Complete data for reproducibility)

3. **Metrics & Analysis**
   - `results/performance_metrics.json` (All execution times, scores)
   - `results/clustering_quality.json` (Silhouette scores, inertia)
   - `results/knn_accuracy.json` (Classification accuracy for all configs)
   - `results/comparison_table.csv` (Sentence-level results)

4. **Visual Exports**
   - `results/pca_static.png` (High-res PNG of PCA view)
   - `results/tsne_p30_static.png`
   - `results/tsne_p5_static.png`
   - `results/tsne_p100_static.png`
   - `results/algorithm_comparison.png` (Side-by-side comparison)

#### Auto-Generated Documentation
- `README.md` automatically updated with:
  - Latest run results
  - Performance metrics
  - Example visualizations
  - Parameter variation analysis
  - Learning insights

---

## 4. Technical Requirements

### 4.1 Environment Setup

#### Operating System Support
- **Primary:** WSL (Windows Subsystem for Linux) - Ubuntu 20.04+
- **Secondary:** Native Linux (Ubuntu, Debian, Fedora)
- **Tertiary:** macOS 11+
- **Not Supported:** Native Windows CMD (must use WSL)

#### Python Requirements
- **Version:** Python 3.10 or 3.11 (tested and recommended)
- **Not Supported:** Python 3.9- (missing type hint features)
- **Not Tested:** Python 3.12+ (may work but not guaranteed)

#### Virtual Environment
- **Primary Tool:** UV (required for this project)
- **Why UV:** 10-100x faster than pip, parallel downloads, better dependency resolution
- **Installation Required:** Must be installed before project setup
- **Fallback:** Miniconda acceptable if UV not available

### 4.2 Core Technologies Stack

#### Mandatory Libraries
```python
# Core Computation (NO SUBSTITUTES ALLOWED)
numpy>=1.24.0,<1.26.0          # Array operations, PCA implementation

# Machine Learning (SPECIFIC VERSIONS)
scikit-learn>=1.3.0,<1.4.0     # t-SNE, KNN, metrics
gensim>=4.3.0,<4.4.0           # Word2Vec for embeddings

# Visualization (REQUIRED)
plotly>=5.17.0,<5.18.0         # Interactive 3D plots
dash>=2.14.0,<2.15.0           # Web-based UI for controls
pandas>=2.1.0,<2.2.0           # Data manipulation

# Utilities
pathlib                         # Safe file operations (built-in)
typing                          # Type hints (built-in)
json                           # Data serialization (built-in)
pickle                         # Python object serialization (built-in)
```

#### Prohibited Libraries
- **sklearn.decomposition.PCA** - Must implement PCA from scratch
- **basic Python loops** for vector operations - Must use NumPy vectorization
- **matplotlib** for final visualizations - Must use Plotly for interactivity

### 4.3 Code Quality Requirements

#### File Organization Rules
```
Maximum Lines Per File: 200
Maximum Lines Per Function: 50
Maximum Function Parameters: 5
Maximum Nesting Depth: 3
```

**When File Exceeds 200 Lines:**
1. Identify logical sections
2. Extract to separate module
3. Use clear naming: `pca_step1_centering.py`, `pca_step2_covariance.py`
4. Maintain dependencies and imports

#### Vectorization Requirements (Critical!)
**Example - WRONG WAY (Python loops):**
```python
# ❌ BAD - Using Python loops
def center_data_wrong(data):
    means = []
    for i in range(data.shape[1]):
        column_sum = 0
        for j in range(data.shape[0]):
            column_sum += data[j, i]
        means.append(column_sum / data.shape[0])
    
    centered = []
    for i in range(data.shape[0]):
        row = []
        for j in range(data.shape[1]):
            row.append(data[i, j] - means[j])
        centered.append(row)
    return np.array(centered)
```

**Example - RIGHT WAY (NumPy vectorization):**
```python
# ✅ GOOD - Using NumPy vectorization
def center_data_correct(data: np.ndarray) -> np.ndarray:
    """Center data by subtracting mean from each feature.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        
    Returns:
        Centered data with same shape
    """
    means = np.mean(data, axis=0)  # Vectorized mean
    centered = data - means        # Vectorized subtraction
    return centered
```

#### Type Hints (Mandatory)
```python
from typing import List, Dict, Tuple, Optional, Union
import numpy as np
from numpy.typing import NDArray

def calculate_covariance(
    data: NDArray[np.float64],
    centered: bool = True
) -> NDArray[np.float64]:
    """Calculate covariance matrix.
    
    Args:
        data: Input data array of shape (n_samples, n_features)
        centered: Whether data is already mean-centered
        
    Returns:
        Covariance matrix of shape (n_features, n_features)
        
    Raises:
        ValueError: If data has fewer than 2 samples
    """
    pass
```

#### Documentation Standards (Google Style)
```python
def reduce_dimensions_pca(
    vectors: NDArray[np.float64],
    n_components: int = 3
) -> Tuple[NDArray[np.float64], NDArray[np.float64], List[float]]:
    """Reduce dimensionality using Principal Component Analysis.
    
    This function implements PCA from scratch using NumPy, following these steps:
    1. Center the data by subtracting the mean
    2. Calculate the covariance matrix
    3. Compute eigenvalues and eigenvectors
    4. Sort components by explained variance
    5. Project data onto top components
    
    Args:
        vectors: Input vectors of shape (n_samples, n_dimensions)
            Example: (100 sentences, 384 embedding dimensions)
        n_components: Number of principal components to keep.
            Default is 3 for 3D visualization.
            
    Returns:
        A tuple containing:
        - reduced_vectors: Projected data of shape (n_samples, n_components)
        - components: Principal components of shape (n_components, n_dimensions)
        - explained_variance_ratio: Variance explained by each component (list)
        
    Raises:
        ValueError: If n_components > n_dimensions
        ValueError: If vectors contains NaN or infinite values
        
    Example:
        >>> vectors = np.random.rand(100, 384)
        >>> reduced, components, variance = reduce_dimensions_pca(vectors)
        >>> reduced.shape
        (100, 3)
        >>> sum(variance)
        0.73  # 73% of variance preserved
        
    Note:
        This is a from-scratch implementation. For production use,
        consider sklearn.decomposition.PCA for better numerical stability.
    """
    pass
```

### 4.4 Performance Requirements

#### Speed Benchmarks (Must Meet These)
| Operation | Dataset Size | Max Time | Target Time |
|-----------|-------------|----------|-------------|
| Data Generation | 100 sentences | 5s | 2s |
| Data Generation | 1000 sentences | 30s | 15s |
| K-Means Clustering | 100 sentences | 2s | 0.5s |
| K-Means Clustering | 1000 sentences | 10s | 3s |
| PCA Reduction | 100 sentences | 1s | 0.01s |
| PCA Reduction | 1000 sentences | 10s | 0.1s |
| t-SNE Reduction | 100 sentences | 30s | 10s |
| t-SNE Reduction | 1000 sentences | 120s | 45s |
| 3D Plot Rendering | Any size | 5s | 2s |
| Full Pipeline | 100 sentences | 60s | 30s |

#### Memory Requirements
- **Maximum RAM Usage:** 2GB total
- **Per-sentence overhead:** <100KB
- **Visualization overhead:** <500MB regardless of dataset size
- **Must work on:** 8GB RAM systems

#### Scalability Requirements
- **Minimum dataset:** 9 sentences (3 per group)
- **Default dataset:** 100 sentences
- **Maximum tested:** 1000 sentences
- **Should gracefully degrade:** If user requests >1000, warn about performance

### 4.5 Security & Safety Requirements

#### Data Privacy
- **No external API calls** for sentence generation (use local generation)
- **No data uploaded** to external services
- **All processing local** on user machine
- **Optional:** Allow loading pre-trained Word2Vec models locally

#### Input Validation (Comprehensive)
```python
def validate_user_inputs(n_sentences: int, domain_choice: int, 
                         n_test: int) -> Tuple[bool, Optional[str]]:
    """Validate all user inputs before processing.
    
    Args:
        n_sentences: Number of sentences to generate
        domain_choice: Domain selection (1-5)
        n_test: Number of test sentences
        
    Returns:
        (is_valid, error_message) - error_message is None if valid
    """
    if not 9 <= n_sentences <= 1000:
        return False, "Sentence count must be between 9 and 1000"
    
    if n_sentences % 3 != 0:
        # Auto-adjust to nearest multiple of 3
        n_sentences = (n_sentences // 3) * 3
        
    if not 1 <= domain_choice <= 5:
        return False, "Domain choice must be between 1 and 5"
    
    if not 3 <= n_test <= 50:
        return False, "Test sentences must be between 3 and 50"
    
    return True, None
```

#### Safe File Operations
```python
from pathlib import Path

# ✅ GOOD - Using pathlib
def save_results(data: dict, filename: str) -> None:
    """Safely save results to file."""
    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True, parents=True)
    
    filepath = output_dir / filename
    # Prevent directory traversal
    filepath = filepath.resolve()
    if not str(filepath).startswith(str(output_dir.resolve())):
        raise ValueError("Invalid filename - potential security issue")
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
```

#### Error Handling
```python
def safe_pca_execution(vectors: np.ndarray) -> dict:
    """Execute PCA with comprehensive error handling."""
    try:
        # Validate input
        if np.any(np.isnan(vectors)):
            raise ValueError("Input vectors contain NaN values")
        
        if np.any(np.isinf(vectors)):
            raise ValueError("Input vectors contain infinite values")
        
        if vectors.shape[0] < 3:
            raise ValueError("Need at least 3 samples for PCA")
        
        # Execute PCA
        result = perform_pca(vectors)
        return {'success': True, 'data': result}
        
    except np.linalg.LinAlgError as e:
        return {'success': False, 'error': f"Linear algebra error: {str(e)}"}
    except ValueError as e:
        return {'success': False, 'error': f"Invalid input: {str(e)}"}
    except Exception as e:
        return {'success': False, 'error': f"Unexpected error: {str(e)}"}
```

---

## 5. Success Criteria

### 5.1 Functional Success (All Must Pass)

#### Data Pipeline
- [ ] User can specify sentence count (9-1000)
- [ ] User can choose from 5 domain options
- [ ] System generates exactly N sentences, balanced across 3 groups
- [ ] Sentences are semantically appropriate for chosen domain
- [ ] All sentences successfully vectorized (no errors)

#### Machine Learning Pipeline
- [ ] K-Means correctly clusters sentences into 3 groups
- [ ] Silhouette score >0.3 (indicating reasonable clustering)
- [ ] KNN classification accuracy >60% (better than random)
- [ ] All normalization methods (Z-Score, Min-Max, IQR) execute without error
- [ ] All distance metrics (Euclidean, Manhattan, Chebyshev) work correctly
- [ ] Results table shows all combinations (k=3 and k=5)

#### Dimensionality Reduction
- [ ] From-scratch PCA completes successfully
- [ ] PCA explained variance ratio calculated correctly
- [ ] PCA produces valid 3D coordinates (no NaN/Inf)
- [ ] t-SNE completes with default parameters
- [ ] t-SNE completes with low perplexity (5)
- [ ] t-SNE completes with high perplexity (100)
- [ ] Both algorithms produce visually distinct outputs

#### Visualization
- [ ] Interactive 3D plot loads in browser
- [ ] User can rotate, zoom, pan the plot
- [ ] Points are correctly colored by group
- [ ] Hover shows full sentence text and all labels
- [ ] Can toggle between PCA and t-SNE views
- [ ] t-SNE parameters can be adjusted via sliders
- [ ] "Recalculate" button works and updates plot
- [ ] Plots export to HTML successfully

### 5.2 Performance Benchmarks (All Must Meet)

#### Speed Requirements
- [ ] PCA execution time <10 seconds (1000 sentences)
- [ ] t-SNE execution time <60 seconds (1000 sentences)
- [ ] 3D plot renders in <3 seconds
- [ ] Parameter adjustment response <5 seconds
- [ ] Full pipeline (100 sentences) <30 seconds

#### Quality Metrics
- [ ] All Python files ≤200 lines
- [ ] All functions have type hints
- [ ] All functions have Google-style docstrings
- [ ] No basic Python loops for vector operations
- [ ] Code passes flake8 linting
- [ ] Code passes mypy type checking

### 5.3 Educational Outcomes (Qualitative Success)

#### Understanding Demonstrated
- [ ] README explains what PCA is in layman terms
- [ ] README explains what t-SNE is in layman terms
- [ ] README shows visual comparison of PCA vs t-SNE
- [ ] Parameter variation results clearly documented
- [ ] Real-world analogies provided for complex concepts
- [ ] Learning insights section describes "aha moments"

#### Parameter Exploration
- [ ] At least 3 different perplexity values tested
- [ ] Visual differences between perplexities documented
- [ ] Explanation of why perplexity matters
- [ ] Comparison of PCA vs t-SNE for same dataset
- [ ] Recommendation for when to use each algorithm

---

## 6. Constraints & Assumptions

### 6.1 Hard Constraints (Cannot Be Changed)

#### Implementation Constraints
- **PCA Algorithm:** MUST be implemented from scratch using ONLY NumPy
  - Cannot use sklearn.decomposition.PCA
  - Cannot use scipy.linalg functions
  - Must follow mathematical steps from PCA_t-SNE_BOOK.pdf
  - Must use eigenvalue decomposition approach

- **t-SNE Algorithm:** MUST use sklearn.manifold.TSNE
  - Cannot implement from scratch (too complex for scope)
  - Must expose perplexity and learning_rate parameters
  - Must track iterations and convergence

- **Vectorization:** ALL array operations must use NumPy
  - No Python for-loops for data processing
  - Exception: Control flow and file I/O can use loops

- **Project Structure:** MUST follow project_guidelines.md exactly
  - Root directory: README.md, main.py, requirements.txt, .gitignore only
  - All code in src/ directory
  - All docs in docs/ directory
  - All results in results/ directory

#### Technical Constraints
- **File Size Limit:** No Python file >200 lines (split if needed)
- **Dependency Versions:** MUST use exact versions in requirements.txt
- **Python Version:** 3.10+ only (type hint compatibility)
- **Virtual Environment:** UV (preferred) or miniconda only

#### Educational Constraints
- **Documentation Level:** Must be understandable by 15-year-old students
- **Technical Jargon:** Must explain every technical term first use
- **Examples:** Must provide real-world analogies
- **README:** Must auto-update with latest 3 runs

### 6.2 Assumptions

#### About the User
- **Technical Level:** Assumes basic command-line familiarity
  - Can navigate directories (cd, ls)
  - Can run Python scripts (python main.py)
  - Can activate virtual environments
  - NO assumption of Python coding skills

- **Environment:** Assumes user has:
  - WSL installed (if on Windows)
  - Python 3.10+ installed
  - 8GB+ RAM
  - Internet connection (for initial setup only)

- **Learning Goals:** Assumes user wants to:
  - Understand ML pipeline end-to-end
  - See visual results
  - Experiment with parameters
  - Learn by doing

#### About the Data
- **Quality:** Assumes generated sentences have sufficient semantic variance
- **Embeddings:** Assumes Word2Vec or transformer embeddings capture meaning
- **Clusters:** Assumes chosen domains naturally form 3 distinct groups
- **Dimensionality:** Assumes original embedding dimension is high enough (100+) for meaningful dimensionality reduction

#### About the Environment
- **Stability:** Assumes Python environment is stable (no corrupt packages)
- **Resources:** Assumes system has adequate:
  - CPU for t-SNE computation
  - RAM for holding dataset
  - Disk space for results
  - Modern browser for visualization

#### About Integration with L16
- **If L16 Available:** Assumes L16 output files are in expected format
- **If L16 Not Available:** System generates data from scratch
- **Compatibility:** Assumes L16 used similar vectorization approach

### 6.3 Dependencies on External Factors

#### Software Dependencies
- **NumPy:** Must be available and working
- **Scikit-learn:** Must be available and working
- **Plotly/Dash:** Must be available for interactive plots
- **Browser:** User must have a modern browser (Chrome, Firefox, Edge)

#### No Dependencies On
- **External APIs:** No OpenAI, no cloud services
- **Pre-trained Models:** Word2Vec can be trained locally if needed
- **Internet:** After initial setup, runs fully offline
- **Specific OS:** Works on WSL, Linux, macOS

---

## 7. Learning Objectives

### 7.1 What This Project Teaches

#### Primary Learning Goals
1. **Complete ML Pipeline:**
   - Data generation and validation
   - Unsupervised learning (clustering)
   - Supervised learning (classification)
   - Dimensionality reduction
   - Result visualization and analysis

2. **PCA Deep Dive:**
   - Mathematical foundations (covariance, eigenvectors)
   - Why it preserves global variance
   - When linear methods fail
   - How to interpret explained variance

3. **t-SNE Understanding:**
   - Non-linear dimensionality reduction
   - Hyperparameter impact (perplexity, learning rate)
   - Local vs global structure preservation
   - Computational complexity trade-offs

4. **Algorithm Comparison:**
   - When to use PCA (fast, global, linear)
   - When to use t-SNE (slow, local, non-linear)
   - Visual trade-offs
   - Practical decision-making

#### Secondary Learning Goals
1. **Software Engineering:**
   - Modular code organization
   - Type hints and documentation
   - Error handling and validation
   - Performance optimization

2. **Data Visualization:**
   - Interactive 3D plots
   - Color encoding strategies
   - User interface design
   - Export formats

3. **Scientific Methodology:**
   - Parameter variation analysis
   - Reproducible results
   - Metric selection
   - Conclusion drawing

### 7.2 Parameter Variations to Explore

#### Experiment 1: t-SNE Perplexity Effect
**Setup:** Run t-SNE with same data, different perplexity values
```
Test Cases:
1. Perplexity = 5   (very local focus)
2. Perplexity = 30  (balanced - default)
3. Perplexity = 100 (global focus)

Keep constant: learning_rate=200, n_iter=1000
```

**Expected Observations:**
- **Low Perplexity (5):**
  - Many small, tight clusters
  - Over-fragmentation of true groups
  - High local detail, poor global structure
  - Useful for: Finding sub-groups within categories

- **Medium Perplexity (30):**
  - Balanced cluster separation
  - Three main groups clearly visible
  - Good compromise between local and global
  - Useful for: General-purpose visualization

- **High Perplexity (100):**
  - Larger, more spread out clusters
  - Less local detail, better global structure
  - May merge similar groups slightly
  - Useful for: High-level overview

**Learning Outcome:** Understanding that perplexity is like "zoom level" - low is microscope, high is telescope.

#### Experiment 2: PCA vs t-SNE Comparison
**Setup:** Same dataset, compare both algorithms
```
Dataset: 100 sentences, 3 groups (Animals/Flowers/Trees)

PCA Setup:
- n_components = 3
- Standard implementation

t-SNE Setup:
- n_components = 3
- perplexity = 30 (balanced)
- learning_rate = 200
```

**Metrics to Compare:**
| Metric | PCA | t-SNE |
|--------|-----|-------|
| Execution Time | ~0.01s | ~10s |
| Cluster Separation | Poor | Excellent |
| Variance Preserved | 73% | N/A |
| Outlier Visibility | Low | High |
| Global Structure | Good | Poor |
| Local Structure | Poor | Excellent |

**Expected Observations:**
- **PCA Results:**
  - Clusters overlap significantly
  - Fast to compute
  - Deterministic (same every time)
  - Good for initial exploration
  - Can see overall data "shape"

- **t-SNE Results:**
  - Clusters well-separated
  - Slow to compute
  - Stochastic (varies each run)
  - Better for final visualization
  - Local patterns very clear

**Learning Outcome:** PCA is for quick checks, t-SNE is for detailed analysis.

#### Experiment 3: Learning Rate Effect
**Setup:** Fix perplexity=30, vary learning rate
```
Test Cases:
1. Learning Rate = 50   (slow, careful)
2. Learning Rate = 200  (balanced - default)
3. Learning Rate = 1000 (fast, aggressive)
```

**Expected Observations:**
- **Low Learning Rate (50):**
  - Slower convergence
  - More iterations needed
  - Smoother optimization
  - Better final quality (usually)

- **High Learning Rate (1000):**
  - Faster convergence
  - Fewer iterations needed
  - Risk of overshooting
  - May get stuck in local minima

**Learning Outcome:** Learning rate is like accelerator pedal - fast isn't always better.

#### Experiment 4: Domain Impact
**Setup:** Same number of sentences, different domains
```
Test Domains:
1. Sentiment (Positive/Negative/Neutral) - EASY separation
2. Emotions (Happy/Sad/Angry) - MEDIUM separation
3. Activities (Sports/Music/Reading) - HARD separation
```

**Expected Observations:**
- Sentiment domain: Clear separation in both PCA and t-SNE
- Emotions domain: Better with t-SNE than PCA
- Activities domain: Overlap even with t-SNE

**Learning Outcome:** Algorithm effectiveness depends on data characteristics.

### 7.3 Real-World Analogies (For README)

#### PCA Explained
"Imagine you're taking a photo of a 3D sculpture. PCA is like choosing the best camera angle to capture the most details in a 2D photo. It finds the angle where the sculpture looks most interesting (highest variance). Fast and simple, but you lose depth information."

#### t-SNE Explained
"t-SNE is like having thousands of magnets that push dissimilar things apart and pull similar things together. It arranges your data points so that neighbors in high dimensions stay neighbors in 3D. Slow and complex, but reveals hidden patterns."

#### Perplexity Explained
"Perplexity is like deciding how many friends to invite to a party. Low perplexity (5 friends) = intimate gathering, everyone knows each other well. High perplexity (100 friends) = big party, you see the overall social network but lose personal connections."

#### Learning Rate Explained
"Learning rate is like how much you turn the steering wheel when driving. Too little (lr=50) and you barely turn at all, taking forever to park. Too much (lr=1000) and you overshoot the parking spot and have to readjust."

---

## 8. README.md Requirements (Auto-Generation)

### 8.1 Dynamic Sections (Must Auto-Update)

After each run, these sections must be automatically updated:

```markdown
## 📊 Latest Results (Auto-Generated)

**Last Updated:** 2025-11-23 14:35:22

### Dataset Information
- **Total Sentences:** 100
- **Domain:** Sentiment Analysis (Positive/Negative/Neutral)
- **Test Sentences:** 10
- **Vector Dimensions:** 384

### Performance Metrics
| Metric | PCA | t-SNE (p=5) | t-SNE (p=30) | t-SNE (p=100) |
|--------|-----|-------------|--------------|---------------|
| Time | 0.004s | 4.3s | 4.7s | 5.1s |
| Quality | Low | Medium | High | Medium |

### Classification Accuracy (KNN)
| Configuration | k=3 | k=5 |
|---------------|-----|-----|
| Euclidean + Z-Score | 87% | 89% |
| Manhattan + Min-Max | 85% | 87% |
| Chebyshev + IQR | 83% | 85% |

### Visualizations
[Generated visualization links and thumbnails]
```

### 8.2 Static Sections (Written Once)

These sections are written once and don't change:
- Abstract
- Applications & Use Cases
- Installation Instructions
- How to Run
- File Structure
- Troubleshooting
- Learning Objectives Explanation
- Contact & License

---

## 9. Deliverables Checklist

### 9.1 Code Files (All in src/)
- [ ] `__init__.py` - Package initialization
- [ ] `data_generator.py` - Sentence generation logic
- [ ] `vectorizer.py` - Word2Vec/embedding creation
- [ ] `kmeans.py` - K-Means clustering implementation
- [ ] `knn_classifier.py` - KNN classification with all variants
- [ ] `pca_from_scratch.py` - NumPy-only PCA implementation
- [ ] `tsne_wrapper.py` - sklearn t-SNE wrapper
- [ ] `visualizer_3d.py` - Plotly 3D visualization
- [ ] `metrics_calculator.py` - All performance metrics
- [ ] `results_table_generator.py` - Create comparison tables
- [ ] `readme_updater.py` - Auto-update README

### 9.2 Documentation Files
- [ ] `docs/PRD.md` - This document
- [ ] `docs/tasks.json` - Implementation plan
- [ ] `README.md` - Main documentation (auto-generated sections)

### 9.3 Result Files (Minimum 3 Runs)
- [ ] `results/run_1/` - All outputs from first run
- [ ] `results/run_2/` - All outputs from second run
- [ ] `results/run_3/` - All outputs from third run
- [ ] Each run must have different parameters

### 9.4 Configuration Files
- [ ] `requirements.txt` - Exact dependency versions
- [ ] `.gitignore` - Secrets and cache protection
- [ ] `.env.example` - Template for any env vars (if needed)

### 9.5 Entry Point
- [ ] `main.py` - Single script to run entire pipeline

---

## 10. Non-Functional Requirements

### 10.1 Usability
- **User Interface:** Simple command-line prompts
- **Error Messages:** Clear, actionable, non-technical language
- **Progress Indicators:** Show progress during long operations
- **Defaults:** Sensible defaults for all parameters
- **Help:** --help flag explains all options

### 10.2 Maintainability
- **Code Comments:** Explain WHY, not just WHAT
- **Module Separation:** Each file has clear, single purpose
- **No Magic Numbers:** All constants defined and named
- **DRY Principle:** No repeated code blocks
- **Testing:** Each function testable independently

### 10.3 Portability
- **Cross-Platform:** Works on WSL, Linux, macOS
- **Path Handling:** Uses pathlib for OS-agnostic paths
- **Encoding:** UTF-8 for all text files
- **Line Endings:** Handles both LF and CRLF
- **Dependencies:** No OS-specific packages

### 10.4 Robustness
- **Input Validation:** Check all user inputs
- **Error Recovery:** Graceful degradation on errors
- **Resource Limits:** Prevent memory overflow
- **Timeout Handling:** Warn if operations take too long
- **Data Integrity:** Validate data at each pipeline stage

---

## 11. Future Enhancements (Out of Scope for V1)

These features are explicitly NOT included in the initial version:

- [ ] Support for 4+ groups (current: 3 groups only)
- [ ] Custom sentence upload (current: generated only)
- [ ] Real-time parameter adjustment (current: must recalculate)
- [ ] Other dimensionality reduction techniques (UMAP, MDS)
- [ ] GPU acceleration
- [ ] Batch processing multiple datasets
- [ ] API for external integration
- [ ] Cloud deployment
- [ ] User accounts and data persistence
- [ ] Collaborative features

---

**END OF PRD**

**Approval Required Before Implementation**

**Version History:**
- V1.0: Initial draft (imported from ChatGPT/Gemini)
- V2.0: Expanded with L16 integration
- V3.0: **Current** - Comprehensive rewrite with full workflow integration, detailed requirements, and educational focus

**Next Steps:**
1. Student/instructor reviews this PRD
2. Feedback incorporated
3. Approval granted
4. Implementation begins following tasks.json
