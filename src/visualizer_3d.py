"""
3D Visualization Module using Plotly

Creates interactive 3D scatter plots of dimensionally-reduced sentence embeddings.
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
from typing import List, Dict, Optional

# Color schemes for different labeling strategies
COLOR_SCHEMES = {
    'true_labels': {
        'colors': ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6'],
        'description': 'True Labels'
    },
    'kmeans': {
        'colors': ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#ffeaa7'],
        'description': 'K-Means Clusters'
    },
    'knn': {
        'colors': ['#fd79a8', '#a29bfe', '#00b894', '#e17055', '#74b9ff'],
        'description': 'KNN Predictions'
    }
}

MARKER_SYMBOLS = ['circle', 'square', 'diamond', 'cross', 'x']


def setup_color_scheme(labels: List[str]) -> Dict[str, str]:
    """
    Create a mapping from labels to colors.

    Args:
        labels: List of all labels

    Returns:
        Dictionary mapping each unique label to a color
    """
    unique_labels = sorted(list(set(labels)))
    colors = COLOR_SCHEMES['true_labels']['colors']

    return {
        label: colors[i % len(colors)]
        for i, label in enumerate(unique_labels)
    }


def setup_marker_shapes(labels: List[str]) -> Dict[str, str]:
    """
    Create a mapping from labels to marker shapes.

    Args:
        labels: List of all labels

    Returns:
        Dictionary mapping each unique label to a marker shape
    """
    unique_labels = sorted(list(set(labels)))

    return {
        label: MARKER_SYMBOLS[i % len(MARKER_SYMBOLS)]
        for i, label in enumerate(unique_labels)
    }


def create_3d_scatter_figure(
    data_3d: np.ndarray,
    labels: List[str],
    sentences: List[str],
    title: str,
    color_map: Optional[Dict[str, str]] = None,
    marker_size: int = 7,
    opacity: float = 0.7
) -> go.Figure:
    """
    Generate an interactive 3D scatter plot figure.

    Args:
        data_3d: 3D coordinates (n_samples, 3)
        labels: Label for each point
        sentences: Original sentence for hover text
        title: Plot title
        color_map: Optional custom color mapping
        marker_size: Size of markers
        opacity: Marker opacity

    Returns:
        Plotly Figure object
    """
    if color_map is None:
        color_map = setup_color_scheme(labels)

    marker_map = setup_marker_shapes(labels)

    fig = go.Figure()

    unique_labels = sorted(list(set(labels)))

    for label in unique_labels:
        indices = [i for i, l in enumerate(labels) if l == label]

        # Create hover text with sentence info
        hover_texts = [
            f"<b>{label}</b><br>{sentences[i][:80]}..."
            if len(sentences[i]) > 80 else f"<b>{label}</b><br>{sentences[i]}"
            for i in indices
        ]

        fig.add_trace(go.Scatter3d(
            x=data_3d[indices, 0],
            y=data_3d[indices, 1],
            z=data_3d[indices, 2],
            mode='markers',
            marker=dict(
                size=marker_size,
                color=color_map.get(label, '#000000'),
                symbol=marker_map.get(label, 'circle'),
                opacity=opacity,
                line=dict(width=0.5, color='white')
            ),
            hovertext=hover_texts,
            hoverinfo='text',
            name=label
        ))

    fig.update_layout(
        title=dict(text=title, x=0.5, font=dict(size=18)),
        scene=dict(
            xaxis_title='Dimension 1',
            yaxis_title='Dimension 2',
            zaxis_title='Dimension 3',
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.2))
        ),
        margin=dict(l=0, r=0, t=50, b=0),
        legend=dict(
            title='Groups',
            yanchor='top',
            y=0.99,
            xanchor='left',
            x=0.01
        ),
        showlegend=True
    )

    return fig


def add_hover_text(
    fig: go.Figure,
    sentences: List[str],
    true_labels: List[str],
    kmeans_labels: Optional[List[int]] = None,
    knn_predictions: Optional[List[str]] = None
) -> go.Figure:
    """
    Add detailed hover information to a figure.

    Args:
        fig: Existing figure
        sentences: Original sentences
        true_labels: True labels
        kmeans_labels: Optional K-Means cluster IDs
        knn_predictions: Optional KNN predictions

    Returns:
        Updated figure
    """
    # This would require modifying trace data
    # For now, hover text is set in create_3d_scatter_figure
    return fig


def save_plot_as_html(fig: go.Figure, output_path: Path) -> None:
    """
    Save a Plotly figure to an HTML file.

    Args:
        fig: Plotly figure
        output_path: Path to save HTML file
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(str(output_path), include_plotlyjs=True)
    print(f"Saved HTML plot to {output_path}")


def save_plot_as_png(
    fig: go.Figure,
    output_path: Path,
    width: int = 1200,
    height: int = 800
) -> None:
    """
    Save a Plotly figure as a PNG image.

    Args:
        fig: Plotly figure
        output_path: Path to save PNG file
        width: Image width in pixels
        height: Image height in pixels
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        fig.write_image(str(output_path), width=width, height=height)
        print(f"Saved PNG plot to {output_path}")
    except Exception as e:
        print(f"Warning: Could not save PNG (kaleido may be missing): {e}")
