"""
Results Table Generator for L17 Project

Creates comprehensive tables showing all KNN classification results.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Dict, Any
import json


def generate_knn_results_table(
    sentences: List[str],
    true_labels: List[str],
    kmeans_labels: List[int],
    knn_results: Dict[str, Any]
) -> pd.DataFrame:
    """
    Generate comprehensive KNN results table.

    Args:
        sentences: Original sentences
        true_labels: Ground truth labels
        kmeans_labels: K-Means cluster assignments
        knn_results: Results from run_all_knn_configurations

    Returns:
        DataFrame with all results
    """
    # Create base dataframe
    df = pd.DataFrame({
        'ID': range(len(sentences)),
        'Sentence': [s[:50] + '...' if len(s) > 50 else s for s in sentences],
        'True_Label': true_labels,
        'KMeans_Cluster': [f"Cluster {l}" for l in kmeans_labels]
    })

    # Add KNN predictions for each configuration
    for config in knn_results.get('configurations', []):
        config_name = config['config_name']
        if 'predictions' in config:
            # For test data results, skip (different length)
            if len(config['predictions']) == len(sentences):
                df[f'KNN_{config_name}'] = config['predictions']

    return df


def generate_test_results_table(
    test_sentences: List[str],
    test_labels: List[str],
    knn_results: Dict[str, Any]
) -> pd.DataFrame:
    """
    Generate results table for test sentences.

    Args:
        test_sentences: Test sentences
        test_labels: True labels for test
        knn_results: KNN results dictionary

    Returns:
        DataFrame with test results
    """
    df = pd.DataFrame({
        'ID': range(len(test_sentences)),
        'Sentence': [s[:50] + '...' if len(s) > 50 else s for s in test_sentences],
        'True_Label': test_labels
    })

    # Add predictions from each configuration
    for config in knn_results.get('configurations', []):
        config_name = config['config_name']
        predictions = config.get('predictions', [])
        if len(predictions) == len(test_sentences):
            df[f'Pred_{config_name}'] = predictions
            # Add correctness indicator
            df[f'Correct_{config_name}'] = [
                'Yes' if pred == true else 'No'
                for pred, true in zip(predictions, test_labels)
            ]

    return df


def generate_accuracy_summary(knn_results: Dict[str, Any]) -> pd.DataFrame:
    """
    Generate accuracy summary table for all configurations.

    Args:
        knn_results: KNN results dictionary

    Returns:
        DataFrame with accuracy by configuration
    """
    rows = []

    for config in knn_results.get('configurations', []):
        norm, dist, k = config['config_name'].split('_')
        rows.append({
            'Normalization': norm,
            'Distance': dist,
            'k': k,
            'Accuracy': f"{config['accuracy']:.1%}",
            'Correct': config['correct'],
            'Total': config['total']
        })

    df = pd.DataFrame(rows)

    # Sort by accuracy
    if len(df) > 0:
        df['Accuracy_num'] = [float(a.strip('%')) / 100 for a in df['Accuracy']]
        df = df.sort_values('Accuracy_num', ascending=False)
        df = df.drop('Accuracy_num', axis=1)

    return df


def export_to_csv(df: pd.DataFrame, filepath: Path) -> None:
    """Export DataFrame to CSV."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Saved CSV to {filepath}")


def export_to_html(df: pd.DataFrame, filepath: Path, title: str = "Results") -> None:
    """Export DataFrame to styled HTML."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{title}</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            h1 {{ color: #333; }}
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #4CAF50; color: white; }}
            tr:nth-child(even) {{ background-color: #f2f2f2; }}
            tr:hover {{ background-color: #ddd; }}
        </style>
    </head>
    <body>
        <h1>{title}</h1>
        {df.to_html(index=False, classes='styled-table')}
    </body>
    </html>
    """

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"Saved HTML to {filepath}")


def export_to_json(df: pd.DataFrame, filepath: Path) -> None:
    """Export DataFrame to JSON."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    df.to_json(filepath, orient='records', indent=2)
    print(f"Saved JSON to {filepath}")


def export_to_excel(df: pd.DataFrame, filepath: Path, sheet_name: str = "Results") -> None:
    """Export DataFrame to Excel."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    try:
        df.to_excel(filepath, index=False, sheet_name=sheet_name)
        print(f"Saved Excel to {filepath}")
    except Exception as e:
        print(f"Warning: Could not save Excel (openpyxl may be missing): {e}")


def export_all_formats(
    df: pd.DataFrame,
    base_path: Path,
    name: str,
    title: str = "Results"
) -> Dict[str, Path]:
    """
    Export DataFrame to all supported formats.

    Args:
        df: DataFrame to export
        base_path: Base directory for exports
        name: Base filename (without extension)
        title: Title for HTML

    Returns:
        Dictionary mapping format to file path
    """
    base_path = Path(base_path)
    paths = {}

    paths['csv'] = base_path / f"{name}.csv"
    export_to_csv(df, paths['csv'])

    paths['html'] = base_path / f"{name}.html"
    export_to_html(df, paths['html'], title)

    paths['json'] = base_path / f"{name}.json"
    export_to_json(df, paths['json'])

    paths['excel'] = base_path / f"{name}.xlsx"
    export_to_excel(df, paths['excel'])

    return paths
