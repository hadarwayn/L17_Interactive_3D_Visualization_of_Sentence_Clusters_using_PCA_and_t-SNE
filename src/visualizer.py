
"""
3D Visualization Module using Plotly

This module is responsible for creating and saving the interactive 3D scatter plots
of the dimensionally-reduced sentence embeddings.
"""

import numpy as np
import plotly.graph_objects as go
from pathlib import Path
from typing import List, Dict, Union

# Define a color map and symbol map for consistent plotting across different runs
# This helps in visually distinguishing the categories.
COLOR_MAP = {
    'Animals': 'blue',
    'Technology': 'green',
    'Positive': 'orange',
    'Negative': 'red',
    'Cluster 0': 'cyan',
    'Cluster 1': 'magenta',
    'Cluster 2': 'yellow',
    # Add more if needed
}

SYMBOL_MAP = {
    'Animals': 'circle',
    'Technology': 'square',
    'Positive': 'diamond',
    'Negative': 'cross',
    'Cluster 0': 'circle-open',
    'Cluster 1': 'square-open',
    'Cluster 2': 'diamond-open',
    # Add more if needed
}

def create_3d_scatter_figure(
    data_3d: np.ndarray,
    labels: List[str],
    sentences: List[str],
    title: str,
) -> go.Figure:
    """
    Generates an interactive 3D scatter plot figure.

    Args:
        data_3d: The 3D coordinates of the data points, shape (n_samples, 3).
        labels: A list of string labels for each data point, used for coloring and grouping.
        sentences: The original sentences corresponding to each data point, for hover text.
        title: The title for the plot.

    Returns:
        go.Figure: The Plotly Figure object for the 3D scatter plot.
    """
    print(f"📊 Creating 3D scatter plot figure: '{title}'...")

    fig = go.Figure()

    # Group data by label to create separate traces for the legend
    unique_labels = sorted(list(set(labels)))

    for label in unique_labels:
        indices = [i for i, l in enumerate(labels) if l == label]
        
        hover_texts = [sentences[i] for i in indices]
        
        fig.add_trace(go.Scatter3d(
            x=data_3d[indices, 0],
            y=data_3d[indices, 1],
            z=data_3d[indices, 2],
            mode='markers',
            marker=dict(
                size=7,
                color=COLOR_MAP.get(label, 'black'),
                symbol=SYMBOL_MAP.get(label, 'circle')
            ),
            hovertext=hover_texts,
            hoverinfo='text',
            name=label
        ))

    # Configure plot layout
    fig.update_layout(
        title=dict(text=title, x=0.5),
        scene=dict(
            xaxis_title='Component 1',
            yaxis_title='Component 2',
            zaxis_title='Component 3'
        ),
        margin=dict(r=20, b=10, l=10, t=40),
        legend_title_text='Groups'
    )
    
    return fig


def save_plot_as_html(fig: go.Figure, output_path: Path):
    """
    Saves a Plotly figure to an HTML file.

    Args:
        fig: The Plotly figure object to save.
        output_path: The file path to save the generated HTML file.
    """
    # Ensure the output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(str(output_path))
    print(f"✅ Interactive plot saved to: {output_path}")

