"""
README Auto-Updater for L17 Project

Automatically updates README.md with latest results and metrics.
"""

import re
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime


def generate_results_section(
    metrics: Dict[str, Any],
    image_paths: Dict[str, str] = None
) -> str:
    """
    Generate the dynamic results section for README.

    Args:
        metrics: Complete metrics dictionary
        image_paths: Dictionary of paths to visualization images

    Returns:
        Markdown formatted results section
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ds = metrics.get('dataset', {})
    pca = metrics.get('pca', {})
    tsne = metrics.get('tsne', {})
    km = metrics.get('kmeans', {})
    knn = metrics.get('knn', {})

    lines = [
        "## Latest Results (Auto-Generated)",
        "",
        f"**Last Updated:** {timestamp}",
        "",
    ]

    # --- Visualizations Section ---
    lines.extend([
        "### Visualizations",
        "",
    ])
    if image_paths:
        if 'pca' in image_paths:
            lines.append("#### PCA Visualization (True Labels)")
            lines.append(f"![PCA Visualization]({image_paths['pca']})")
            lines.append("")
        if 'tsne' in image_paths:
            lines.append("#### t-SNE Visualization (True Labels)")
            lines.append(f"![t-SNE Visualization]({image_paths['tsne']})")
            lines.append("")
    else:
        lines.append("_Visualizations not generated in the last run._")
    
    lines.append("")

    # --- Metrics Sections ---
    lines.extend([
        "### Dataset Information",
        f"- **Total Sentences:** {ds.get('n_sentences', 'N/A')}",
        f"- **Domain:** {ds.get('domain', 'N/A')}",
        f"- **Groups:** {', '.join(ds.get('groups', []))}",
        f"- **Test Sentences:** {ds.get('n_test', 'N/A')}",
        f"- **Vector Dimensions:** {ds.get('n_dimensions', 'N/A')}",
        "",
        "### Performance Metrics",
        "",
        "| Algorithm | Time | Quality Metric |",
        "|-----------|------|----------------|",
        f"| PCA | {pca.get('execution_time_sec', 'N/A')}s | Explained: {pca.get('total_explained_variance', 'N/A')} |",
    ])

    # Handle both single and multiple t-SNE runs
    if 'perplexity' in tsne:
        tsne_runs = [tsne]  # It's a single run dictionary
    else:
        tsne_runs = tsne.values()

    for result in tsne_runs:
        perp = result.get('perplexity', '?')
        time_s = result.get('execution_time_sec', 'N/A')
        kl = result.get('kl_divergence', 'N/A')
        if perp > 0: # Only show valid runs
            lines.append(f"| t-SNE (p={perp}) | {time_s}s | KL: {kl} |")

    lines.extend([
        "",
        "### Clustering Quality",
        f"- **Silhouette Score:** {km.get('silhouette_score', 'N/A')}",
        f"- **Adjusted Rand Index:** {km.get('adjusted_rand_index', 'N/A')}",
        "",
        "### KNN Classification",
        f"- **Best Configuration:** {knn.get('best_configuration', 'N/A')}",
        f"- **Best Accuracy:** {knn.get('best_accuracy', 'N/A')}",
        "",
    ])

    return "\n".join(lines)


def generate_accuracy_table(knn_metrics: Dict[str, Any]) -> str:
    """Generate KNN accuracy table."""
    lines = [
        "### Classification Accuracy (KNN)",
        "",
        "| Configuration | k=3 | k=5 |",
        "|---------------|-----|-----|",
    ]

    all_configs = knn_metrics.get('all_configurations', {})

    # Group by normalization + distance
    grouped = {}
    for config, accuracy in all_configs.items():
        parts = config.rsplit('_', 1)
        if len(parts) == 2:
            base, k_val = parts
            if base not in grouped:
                grouped[base] = {}
            grouped[base][k_val] = accuracy

    for base, k_values in grouped.items():
        k3 = k_values.get('k3', 'N/A')
        k5 = k_values.get('k5', 'N/A')
        if isinstance(k3, float):
            k3 = f"{k3:.1%}"
        if isinstance(k5, float):
            k5 = f"{k5:.1%}"
        lines.append(f"| {base} | {k3} | {k5} |")

    lines.append("")
    return "\n".join(lines)


def update_readme(
    readme_path: Path,
    metrics: Dict[str, Any],
    image_paths: Dict[str, str] = None,
    start_marker: str = "<!-- RESULTS_START -->",
    end_marker: str = "<!-- RESULTS_END -->"
) -> bool:
    """
    Update the README.md with latest results.

    Args:
        readme_path: Path to README.md
        metrics: Metrics dictionary
        image_paths: Dictionary of paths to visualization images
        start_marker: Marker indicating start of dynamic section
        end_marker: Marker indicating end of dynamic section

    Returns:
        True if update was successful
    """
    readme_path = Path(readme_path)

    if not readme_path.exists():
        print(f"README not found at {readme_path}")
        return False

    # Read current content
    content = readme_path.read_text(encoding='utf-8')

    # Generate new results section
    results_section = generate_results_section(metrics, image_paths)
    accuracy_table = generate_accuracy_table(metrics.get('knn', {}))

    new_section = f"""
{start_marker}

{results_section}

{accuracy_table}

{end_marker}
"""

    # Check if markers exist
    if start_marker in content and end_marker in content:
        # Replace existing section
        pattern = f"{re.escape(start_marker)}.*?{re.escape(end_marker)}"
        new_content = re.sub(pattern, new_section.strip(), content, flags=re.DOTALL)
    else:
        # Append to end if markers don't exist
        new_content = content + "\n\n" + new_section

    # Write updated content
    readme_path.write_text(new_content, encoding='utf-8')
    print(f"README updated at {readme_path}")

    return True


def add_markers_to_readme(readme_path: Path) -> None:
    """
    Add result markers to README if they don't exist.

    Args:
        readme_path: Path to README.md
    """
    readme_path = Path(readme_path)
    content = readme_path.read_text(encoding='utf-8')

    start_marker = "<!-- RESULTS_START -->"
    end_marker = "<!-- RESULTS_END -->"

    if start_marker not in content:
        # Find a good place to insert (after first major section)
        insertion_point = content.find("\n## ")
        if insertion_point == -1:
            insertion_point = len(content)

        markers = f"\n\n{start_marker}\n\n{end_marker}\n\n"
        new_content = content[:insertion_point] + markers + content[insertion_point:]
        readme_path.write_text(new_content, encoding='utf-8')
        print("Added result markers to README")


def create_static_readme_sections() -> str:
    """
    Create the static sections of README that don't change.

    Returns:
        Static README content
    """
    return '''# L17 - Interactive 3D Visualization of Sentence Clusters

A comprehensive ML pipeline for visualizing high-dimensional sentence embeddings
using PCA (from scratch) and t-SNE, with K-Means clustering and KNN classification.

## Features

- Interactive data generation with 5 domain options
- K-Means clustering with quality metrics
- KNN classification with 18 configurations
- PCA dimensionality reduction (NumPy from scratch)
- t-SNE with adjustable parameters
- Interactive 3D visualizations with Plotly/Dash
- Comprehensive results export

## Quick Start

```bash
# Create virtual environment
uv venv
source .venv/bin/activate  # Linux/Mac
.venv\\Scripts\\activate   # Windows

# Install dependencies
uv pip install -r requirements.txt

# Run the application
python main.py
```

<!-- RESULTS_START -->

<!-- RESULTS_END -->

## Project Structure

```
L17/
├── main.py              # Entry point
├── requirements.txt     # Dependencies
├── src/                 # Source code
│   ├── user_interface.py
│   ├── data_generator.py
│   ├── vectorizer.py
│   ├── kmeans_clustering.py
│   ├── knn_classifier.py
│   ├── pca_complete.py
│   ├── tsne_wrapper.py
│   └── dash_app.py
├── docs/                # Documentation
└── results/             # Output files
```

## License

Open source - free to use and modify.
'''
