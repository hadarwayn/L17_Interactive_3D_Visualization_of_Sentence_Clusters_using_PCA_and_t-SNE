"""
Dash Web Application for L17 Project

Interactive web UI with sliders for t-SNE parameters and visualization controls.
"""

import dash
from dash import dcc, html, Input, Output, State, callback_context
import numpy as np
from pathlib import Path
from typing import Dict, Any, Optional

from src.pca_complete import pca_reduce_to_3d
from src.tsne_wrapper import tsne_reduce_to_3d
from src.visualizer_3d import create_3d_scatter_figure
from src.comparison_visualizer import create_comparison_view


def create_dash_app(data: Dict[str, Any]) -> dash.Dash:
    """
    Create and configure the Dash application.

    Args:
        data: Dictionary containing sentences, vectors, and labels

    Returns:
        Configured Dash app
    """
    app = dash.Dash(__name__)
    app.title = "L17 - 3D Sentence Cluster Visualizer"

    # Store data in app
    app.data = data

    app.layout = setup_layout()
    register_callbacks(app)

    return app


def setup_layout() -> html.Div:
    """
    Define the Dash app layout.

    Returns:
        Main layout component
    """
    return html.Div([
        # Header
        html.Div([
            html.H1("Interactive 3D Visualization of Sentence Clusters"),
            html.P("Compare PCA and t-SNE dimensionality reduction")
        ], style={'textAlign': 'center', 'padding': '20px'}),

        # Main content
        html.Div([
            # Left sidebar - Controls
            html.Div([
                create_parameter_controls()
            ], style={
                'width': '250px',
                'padding': '20px',
                'backgroundColor': '#f8f9fa',
                'borderRadius': '8px'
            }),

            # Main visualization area
            html.Div([
                dcc.Loading(
                    id="loading",
                    type="circle",
                    children=[
                        dcc.Graph(id='main-3d-plot', style={'height': '70vh'})
                    ]
                )
            ], style={'flex': '1', 'padding': '20px'})

        ], style={'display': 'flex', 'gap': '20px', 'padding': '20px'}),

        # Comparison view (initially hidden)
        html.Div(id='comparison-container', style={'display': 'none'}, children=[
            html.Hr(),
            html.H3("PCA vs t-SNE Comparison", style={'textAlign': 'center'}),
            dcc.Graph(id='comparison-plot', style={'height': '60vh'})
        ]),

        # Footer with metrics
        html.Div(id='metrics-display', style={
            'padding': '20px',
            'backgroundColor': '#f8f9fa',
            'margin': '20px',
            'borderRadius': '8px'
        })

    ], style={'fontFamily': 'Arial, sans-serif'})


def create_parameter_controls() -> html.Div:
    """
    Create the parameter control panel.

    Returns:
        Control panel component
    """
    return html.Div([
        html.H3("Controls"),

        # Algorithm selector
        html.Label("Algorithm:", style={'fontWeight': 'bold'}),
        dcc.Dropdown(
            id='algorithm-dropdown',
            options=[
                {'label': 'PCA (from scratch)', 'value': 'pca'},
                {'label': 't-SNE (sklearn)', 'value': 'tsne'}
            ],
            value='pca',
            clearable=False
        ),

        html.Hr(),

        # Coloring strategy
        html.Label("Color by:", style={'fontWeight': 'bold'}),
        dcc.Dropdown(
            id='coloring-dropdown',
            options=[
                {'label': 'True Labels', 'value': 'true'},
                {'label': 'K-Means Clusters', 'value': 'kmeans'}
            ],
            value='true',
            clearable=False
        ),

        html.Hr(),

        # t-SNE controls (shown only when t-SNE selected)
        html.Div(id='tsne-controls', style={'display': 'none'}, children=[
            html.Label("Perplexity:", style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='perplexity-slider',
                min=5, max=100, step=5, value=30,
                marks={i: str(i) for i in [5, 30, 50, 100]}
            ),

            html.Br(),

            html.Label("Learning Rate:", style={'fontWeight': 'bold'}),
            dcc.Slider(
                id='learning-rate-slider',
                min=50, max=1000, step=50, value=200,
                marks={i: str(i) for i in [50, 200, 500, 1000]}
            ),

            html.Br(),

            html.Button(
                'Recalculate t-SNE',
                id='recalculate-button',
                n_clicks=0,
                style={
                    'width': '100%',
                    'padding': '10px',
                    'backgroundColor': '#3498db',
                    'color': 'white',
                    'border': 'none',
                    'borderRadius': '5px',
                    'cursor': 'pointer'
                }
            ),

            html.Hr()
        ]),

        # Action buttons
        html.Button(
            'Compare PCA & t-SNE',
            id='compare-button',
            n_clicks=0,
            style={
                'width': '100%',
                'padding': '10px',
                'marginBottom': '10px',
                'backgroundColor': '#2ecc71',
                'color': 'white',
                'border': 'none',
                'borderRadius': '5px'
            }
        ),

        html.Button(
            'Export to HTML',
            id='export-button',
            n_clicks=0,
            style={
                'width': '100%',
                'padding': '10px',
                'backgroundColor': '#9b59b6',
                'color': 'white',
                'border': 'none',
                'borderRadius': '5px'
            }
        ),

        html.Div(id='export-status', style={'marginTop': '10px'})

    ])


def register_callbacks(app: dash.Dash) -> None:
    """
    Register all Dash callbacks.

    Args:
        app: Dash application instance
    """

    @app.callback(
        Output('tsne-controls', 'style'),
        Input('algorithm-dropdown', 'value')
    )
    def toggle_tsne_controls(algorithm: str):
        if algorithm == 'tsne':
            return {'display': 'block'}
        return {'display': 'none'}

    @app.callback(
        [Output('main-3d-plot', 'figure'),
         Output('metrics-display', 'children')],
        [Input('algorithm-dropdown', 'value'),
         Input('coloring-dropdown', 'value'),
         Input('recalculate-button', 'n_clicks')],
        [State('perplexity-slider', 'value'),
         State('learning-rate-slider', 'value')]
    )
    def update_main_plot(algorithm, coloring, n_clicks, perplexity, learning_rate):
        data = app.data
        vectors = data['sentence_vectors']
        sentences = data['sentences']

        if coloring == 'true':
            labels = data['true_labels']
        else:
            labels = [f"Cluster {l}" for l in data.get('kmeans_labels', data['true_labels'])]

        if algorithm == 'pca':
            reduced, _, ratios, time_taken = pca_reduce_to_3d(vectors)
            title = "3D Visualization - PCA"
            metrics = html.Div([
                html.H4("PCA Metrics"),
                html.P(f"Execution time: {time_taken:.4f}s"),
                html.P(f"Explained variance: {[f'{r:.1%}' for r in ratios]}")
            ])
        else:
            reduced, result_metrics = tsne_reduce_to_3d(
                vectors, perplexity=perplexity, learning_rate=learning_rate
            )
            title = f"3D Visualization - t-SNE (perplexity={perplexity})"
            metrics = html.Div([
                html.H4("t-SNE Metrics"),
                html.P(f"Execution time: {result_metrics['execution_time_sec']}s"),
                html.P(f"KL Divergence: {result_metrics['kl_divergence']:.4f}"),
                html.P(f"Iterations: {result_metrics['n_iter']}")
            ])

        fig = create_3d_scatter_figure(reduced, labels, sentences, title)

        return fig, metrics

    @app.callback(
        [Output('comparison-container', 'style'),
         Output('comparison-plot', 'figure')],
        Input('compare-button', 'n_clicks'),
        [State('perplexity-slider', 'value'),
         State('learning-rate-slider', 'value'),
         State('coloring-dropdown', 'value')]
    )
    def toggle_comparison(n_clicks, perplexity, learning_rate, coloring):
        if n_clicks % 2 == 0:
            return {'display': 'none'}, {}

        data = app.data
        vectors = data['sentence_vectors']
        sentences = data['sentences']

        if coloring == 'true':
            labels = data['true_labels']
        else:
            labels = [f"Cluster {l}" for l in data.get('kmeans_labels', data['true_labels'])]

        pca_reduced, _, _, _ = pca_reduce_to_3d(vectors)
        tsne_reduced, _ = tsne_reduce_to_3d(vectors, perplexity=perplexity)

        fig = create_comparison_view(
            pca_reduced, tsne_reduced, labels, sentences, perplexity
        )

        return {'display': 'block'}, fig


def run_app(data: Dict[str, Any], debug: bool = True, port: int = 8050) -> None:
    """
    Run the Dash application.

    Args:
        data: Data dictionary with sentences, vectors, labels
        debug: Enable debug mode
        port: Port number
    """
    app = create_dash_app(data)
    print(f"Starting Dash app at http://127.0.0.1:{port}/")
    app.run(debug=debug, port=port)
