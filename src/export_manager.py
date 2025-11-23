"""
Export Manager for L17 Project

Handles exporting all visualizations and data files.
"""

import numpy as np
import json
import pickle
from pathlib import Path
from typing import Dict, Any, List
import plotly.graph_objects as go


def export_visualization_html(
    fig: go.Figure,
    filepath: Path,
    include_plotlyjs: bool = True
) -> None:
    """Export Plotly figure to interactive HTML."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(str(filepath), include_plotlyjs=include_plotlyjs)
    print(f"Exported HTML: {filepath}")


def export_visualization_png(
    fig: go.Figure,
    filepath: Path,
    width: int = 1920,
    height: int = 1080
) -> bool:
    """
    Export Plotly figure to PNG.

    Args:
        fig: Plotly figure
        filepath: Output path
        width: Image width
        height: Image height

    Returns:
        True if successful
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    try:
        fig.write_image(str(filepath), width=width, height=height)
        print(f"Exported PNG: {filepath}")
        return True
    except Exception as e:
        print(f"Warning: PNG export failed (kaleido may be required): {e}")
        return False


def export_coordinates_npy(
    coords: np.ndarray,
    filepath: Path
) -> None:
    """Export coordinates to NumPy binary file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    np.save(filepath, coords)
    print(f"Exported NPY: {filepath}")


def export_dataset_pkl(data: Dict[str, Any], filepath: Path) -> None:
    """Export complete dataset to pickle file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    # Convert numpy arrays for pickling
    save_data = {}
    for key, value in data.items():
        if isinstance(value, np.ndarray):
            save_data[key] = value
        else:
            save_data[key] = value

    with open(filepath, 'wb') as f:
        pickle.dump(save_data, f)

    print(f"Exported PKL: {filepath}")


def export_metrics_json(metrics: Dict[str, Any], filepath: Path) -> None:
    """Export metrics to JSON file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    # Convert numpy types to Python types
    def convert(obj):
        if isinstance(obj, np.ndarray):
            return obj.tolist()
        if isinstance(obj, (np.int32, np.int64)):
            return int(obj)
        if isinstance(obj, (np.float32, np.float64)):
            return float(obj)
        if isinstance(obj, dict):
            return {k: convert(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [convert(v) for v in obj]
        return obj

    with open(filepath, 'w') as f:
        json.dump(convert(metrics), f, indent=2)

    print(f"Exported JSON: {filepath}")


def export_all_results(
    results_dir: Path,
    pca_fig: go.Figure,
    pca_coords: np.ndarray,
    tsne_results: Dict[str, Dict],
    full_data: Dict[str, Any],
    metrics: Dict[str, Any]
) -> Dict[str, Path]:
    """
    Export all visualization and data files.

    Args:
        results_dir: Base results directory
        pca_fig: PCA visualization figure
        pca_coords: PCA 3D coordinates
        tsne_results: t-SNE results for different perplexities
        full_data: Complete dataset
        metrics: All performance metrics

    Returns:
        Dictionary of exported file paths
    """
    results_dir = Path(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    exported = {}

    # Export PCA visualization
    exported['pca_html'] = results_dir / "pca_visualization.html"
    export_visualization_html(pca_fig, exported['pca_html'])

    exported['pca_png'] = results_dir / "pca_static.png"
    export_visualization_png(pca_fig, exported['pca_png'])

    # Export PCA coordinates
    exported['pca_coords'] = results_dir / "pca_coordinates.npy"
    export_coordinates_npy(pca_coords, exported['pca_coords'])

    # Export t-SNE results for each perplexity
    for key, result in tsne_results.items():
        perp = result.get('perplexity', 30)
        coords = result.get('reduced_vectors')

        if coords is not None:
            coords_path = results_dir / f"tsne_coordinates_p{int(perp)}.npy"
            export_coordinates_npy(coords, coords_path)
            exported[f'tsne_coords_p{int(perp)}'] = coords_path

    # Export full dataset
    exported['dataset'] = results_dir / "full_dataset.pkl"
    export_dataset_pkl(full_data, exported['dataset'])

    # Export metrics
    exported['metrics'] = results_dir / "performance_metrics.json"
    export_metrics_json(metrics, exported['metrics'])

    print(f"\nExported {len(exported)} files to {results_dir}")
    return exported


def create_run_directory(base_dir: Path, run_number: int) -> Path:
    """Create a numbered run directory."""
    run_dir = Path(base_dir) / f"run_{run_number}"
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def list_exported_files(results_dir: Path) -> List[Path]:
    """List all exported files in results directory."""
    results_dir = Path(results_dir)
    if not results_dir.exists():
        return []

    files = []
    for ext in ['*.html', '*.png', '*.npy', '*.pkl', '*.json', '*.csv', '*.xlsx']:
        files.extend(results_dir.glob(ext))

    return sorted(files)
