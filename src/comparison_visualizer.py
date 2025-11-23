"""
Comparison Visualization Module for L17 Project

Creates side-by-side and toggle views for PCA vs t-SNE comparison.
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import List, Dict, Optional
from src.visualizer_3d import setup_color_scheme, setup_marker_shapes


def create_comparison_view(
    pca_coords: np.ndarray,
    tsne_coords: np.ndarray,
    labels: List[str],
    sentences: List[str],
    tsne_perplexity: float = 30
) -> go.Figure:
    """
    Create a side-by-side comparison of PCA and t-SNE.

    Args:
        pca_coords: PCA 3D coordinates
        tsne_coords: t-SNE 3D coordinates
        labels: Labels for each point
        sentences: Original sentences
        tsne_perplexity: Perplexity value used for t-SNE

    Returns:
        Plotly figure with side-by-side comparison
    """
    color_map = setup_color_scheme(labels)
    marker_map = setup_marker_shapes(labels)
    unique_labels = sorted(list(set(labels)))

    # Create subplots with two 3D scenes
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{'type': 'scene'}, {'type': 'scene'}]],
        subplot_titles=['PCA', f't-SNE (perplexity={tsne_perplexity})'],
        horizontal_spacing=0.05
    )

    # Add PCA traces
    for label in unique_labels:
        indices = [i for i, l in enumerate(labels) if l == label]
        hover_texts = [
            f"<b>{label}</b><br>{sentences[i][:60]}..."
            for i in indices
        ]

        fig.add_trace(
            go.Scatter3d(
                x=pca_coords[indices, 0],
                y=pca_coords[indices, 1],
                z=pca_coords[indices, 2],
                mode='markers',
                marker=dict(
                    size=6,
                    color=color_map[label],
                    symbol=marker_map[label],
                    opacity=0.7
                ),
                hovertext=hover_texts,
                hoverinfo='text',
                name=label,
                legendgroup=label,
                showlegend=True
            ),
            row=1, col=1
        )

    # Add t-SNE traces
    for label in unique_labels:
        indices = [i for i, l in enumerate(labels) if l == label]
        hover_texts = [
            f"<b>{label}</b><br>{sentences[i][:60]}..."
            for i in indices
        ]

        fig.add_trace(
            go.Scatter3d(
                x=tsne_coords[indices, 0],
                y=tsne_coords[indices, 1],
                z=tsne_coords[indices, 2],
                mode='markers',
                marker=dict(
                    size=6,
                    color=color_map[label],
                    symbol=marker_map[label],
                    opacity=0.7
                ),
                hovertext=hover_texts,
                hoverinfo='text',
                name=label,
                legendgroup=label,
                showlegend=False  # Avoid duplicate legend
            ),
            row=1, col=2
        )

    fig.update_layout(
        title=dict(text='PCA vs t-SNE Comparison', x=0.5, font=dict(size=18)),
        height=600,
        margin=dict(l=0, r=0, t=80, b=0),
        legend=dict(
            title='Groups',
            yanchor='top',
            y=0.99,
            xanchor='left',
            x=1.02
        )
    )

    return fig


def create_side_by_side(
    coords_list: List[np.ndarray],
    labels: List[str],
    sentences: List[str],
    titles: List[str]
) -> go.Figure:
    """
    Create side-by-side view for multiple algorithm results.

    Args:
        coords_list: List of coordinate arrays
        labels: Labels for each point
        sentences: Original sentences
        titles: Title for each subplot

    Returns:
        Plotly figure with multiple 3D subplots
    """
    n_plots = len(coords_list)
    color_map = setup_color_scheme(labels)
    unique_labels = sorted(list(set(labels)))

    # Create subplots
    specs = [[{'type': 'scene'} for _ in range(n_plots)]]
    fig = make_subplots(
        rows=1, cols=n_plots,
        specs=specs,
        subplot_titles=titles,
        horizontal_spacing=0.02
    )

    for col, coords in enumerate(coords_list, start=1):
        for label in unique_labels:
            indices = [i for i, l in enumerate(labels) if l == label]

            fig.add_trace(
                go.Scatter3d(
                    x=coords[indices, 0],
                    y=coords[indices, 1],
                    z=coords[indices, 2],
                    mode='markers',
                    marker=dict(size=5, color=color_map[label], opacity=0.7),
                    name=label,
                    legendgroup=label,
                    showlegend=(col == 1)
                ),
                row=1, col=col
            )

    fig.update_layout(
        height=500,
        title=dict(text='Algorithm Comparison', x=0.5),
        margin=dict(l=0, r=0, t=80, b=0)
    )

    return fig


def add_toggle_buttons(fig: go.Figure) -> go.Figure:
    """
    Add toggle buttons for switching between views.

    Args:
        fig: Existing figure

    Returns:
        Figure with toggle buttons added
    """
    fig.update_layout(
        updatemenus=[
            dict(
                type='buttons',
                direction='right',
                x=0.5,
                y=1.15,
                xanchor='center',
                buttons=[
                    dict(
                        label='Both Views',
                        method='update',
                        args=[{'visible': [True] * len(fig.data)}]
                    ),
                    dict(
                        label='PCA Only',
                        method='update',
                        args=[{
                            'visible': [i < len(fig.data) // 2 for i in range(len(fig.data))]
                        }]
                    ),
                    dict(
                        label='t-SNE Only',
                        method='update',
                        args=[{
                            'visible': [i >= len(fig.data) // 2 for i in range(len(fig.data))]
                        }]
                    )
                ]
            )
        ]
    )

    return fig


def create_perplexity_comparison(
    perplexity_results: Dict[str, Dict],
    labels: List[str],
    sentences: List[str]
) -> go.Figure:
    """
    Create comparison view for different perplexity values.

    Args:
        perplexity_results: Dictionary with results for each perplexity
        labels: Labels for each point
        sentences: Original sentences

    Returns:
        Plotly figure comparing perplexity effects
    """
    coords_list = []
    titles = []

    for key, result in sorted(perplexity_results.items()):
        coords_list.append(result['reduced_vectors'])
        perp = result['perplexity']
        titles.append(f'Perplexity = {int(perp)}')

    return create_side_by_side(coords_list, labels, sentences, titles)
