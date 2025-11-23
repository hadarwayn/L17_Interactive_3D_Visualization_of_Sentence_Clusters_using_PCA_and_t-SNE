#!/usr/bin/env python3
"""
L17 - Interactive 3D Visualization of Sentence Clusters with Full ML Pipeline

Main entry point that orchestrates the complete workflow:
1. User prompts for configuration
2. Sentence generation and vectorization
3. K-Means clustering
4. KNN classification with multiple configurations
5. PCA and t-SNE dimensionality reduction
6. Interactive 3D visualization

Run: python main.py
"""

import sys
import time
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.user_interface import get_user_configuration
from src.data_generator import generate_sentences
from src.vectorizer import SentenceVectorizer, validate_vectors
from src.data_validator import validate_dataset, save_dataset, create_pipeline_results
from src.kmeans_clustering import run_kmeans, compare_clusters_to_truth
from src.clustering_metrics import calculate_all_metrics, generate_clustering_report
from src.cluster_analyzer import (
    analyze_cluster_quality,
    identify_misclassified_sentences,
    explain_clustering_result
)
from src.test_generator import generate_test_sentences
from src.knn_classifier import run_all_knn_configurations
from src.pca_complete import pca_reduce_to_3d
from src.tsne_wrapper import tsne_reduce_to_3d
from src.tsne_experiments import run_perplexity_experiments
from src.visualizer_3d import create_3d_scatter_figure, save_plot_as_html, save_plot_as_png
from src.comparison_visualizer import create_comparison_view
from src.results_table_generator import generate_accuracy_summary, export_to_csv, export_to_html
from src.export_manager import export_metrics_json
from src.metrics_aggregator import (
    create_metrics_structure, add_dataset_metrics, add_pca_metrics,
    add_tsne_metrics, add_kmeans_metrics, add_knn_metrics,
    add_pipeline_metrics, generate_metrics_report
)
from src.readme_updater import update_readme


def run_pipeline():
    """Run the complete ML pipeline."""
    pipeline_start = time.time()
    stage_times = {}
    
    # Paths for generated images, to be used in README
    pca_img_path = None
    tsne_img_path = None

    print("=" * 60)
    print("  L17 - Interactive 3D Visualization Pipeline")
    print("=" * 60)

    # ========== PHASE 1: User Configuration ==========
    print("\n" + "=" * 50)
    print("PHASE 1: Configuration")
    print("=" * 50)

    try:
        n_sentences, domain_name, groups, n_test = get_user_configuration()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return

    # ========== PHASE 2: Data Generation ==========
    print("\n" + "=" * 50)
    print("PHASE 2: Data Generation")
    print("=" * 50)

    stage_start = time.time()
    print(f"\nGenerating {n_sentences} sentences for domain: {domain_name}...")

    sentences, true_labels = generate_sentences(n_sentences, domain_name, groups)
    print(f"Generated {len(sentences)} sentences across {len(set(true_labels))} groups")

    print("\nVectorizing sentences...")
    vectorizer = SentenceVectorizer(n_dimensions=100)
    vectors = vectorizer.fit_transform(sentences)

    if not validate_vectors(vectors):
        print("ERROR: Vector validation failed!")
        return

    print(f"Vectors shape: {vectors.shape}")
    stage_times['data_generation'] = time.time() - stage_start

    # ========== PHASE 3: K-Means Clustering ==========
    print("\n" + "=" * 50)
    print("PHASE 3: K-Means Clustering")
    print("=" * 50)

    stage_start = time.time()
    kmeans_labels, centroids = run_kmeans(vectors, k=3)

    from sklearn.metrics import silhouette_score
    silhouette = silhouette_score(vectors, kmeans_labels)
    print(f"Silhouette Score: {silhouette:.4f}")

    comparison = compare_clusters_to_truth(kmeans_labels, true_labels)
    print(f"Adjusted Rand Index: {comparison['adjusted_rand_index']:.4f}")

    cluster_metrics = calculate_all_metrics(vectors, kmeans_labels, true_labels)
    report = generate_clustering_report(cluster_metrics, comparison['cluster_mapping'])
    print(report)

    analysis = analyze_cluster_quality(kmeans_labels, true_labels, silhouette)
    print(analysis)

    misclassified = identify_misclassified_sentences(
        sentences, kmeans_labels, true_labels, comparison['cluster_mapping']
    )

    explanation = explain_clustering_result(
        domain_name, groups, silhouette, cluster_metrics,
        len(misclassified), len(sentences)
    )
    print(explanation)
    stage_times['kmeans'] = time.time() - stage_start

    # ========== PHASE 4: Test Generation & KNN ==========
    print("\n" + "=" * 50)
    print("PHASE 4: Test Generation & KNN Classification")
    print("=" * 50)

    stage_start = time.time()
    print(f"\nGenerating {n_test} test sentences...")

    test_sentences, test_labels = generate_test_sentences(
        n_test, domain_name, groups, sentences
    )
    test_vectors = vectorizer.transform(test_sentences)

    print(f"Generated {len(test_sentences)} test sentences")

    knn_results = run_all_knn_configurations(
        vectors, true_labels, test_vectors, test_labels,
        use_clusters=True, cluster_labels=kmeans_labels.tolist()
    )
    stage_times['knn'] = time.time() - stage_start

    # ========== PHASE 5: PCA Dimensionality Reduction ==========
    print("\n" + "=" * 50)
    print("PHASE 5: PCA Dimensionality Reduction")
    print("=" * 50)

    stage_start = time.time()
    pca_coords, pca_components, pca_variance, pca_time = pca_reduce_to_3d(vectors)
    stage_times['pca'] = time.time() - stage_start

    # ========== PHASE 6: t-SNE Experiments ==========
    print("\n" + "=" * 50)
    print("PHASE 6: t-SNE Experiments")
    print("=" * 50)

    stage_start = time.time()
    
    n_samples = vectors.shape[0]
    candidate_perplexities = [5, 30, 100]
    valid_perplexities = [p for p in candidate_perplexities if p < n_samples]

    tsne_coords = None
    tsne_metrics = {}
    default_perplexity = 0
    tsne_perplexity_results = {}

    if not valid_perplexities:
        print("Skipping t-SNE experiments: n_samples is too low for any perplexity values.")
    else:
        tsne_perplexity_results = run_perplexity_experiments(vectors, valid_perplexities)

        if 30 in valid_perplexities:
            default_perplexity = 30
        else:
            default_perplexity = max(valid_perplexities)

        result_key = f'perplexity_{default_perplexity}'
        if tsne_perplexity_results and result_key in tsne_perplexity_results:
            tsne_coords = tsne_perplexity_results[result_key]['reduced_vectors']
            tsne_metrics = tsne_perplexity_results[result_key]['metrics']
            print(f"Using t-SNE results from perplexity={default_perplexity} for visualizations.")
        else:
            print("Warning: Could not get default t-SNE results for visualization.")

    stage_times['tsne'] = time.time() - stage_start

    # ========== PHASE 7: Create Visualizations ==========
    print("\n" + "=" * 50)
    print("PHASE 7: Creating Visualizations")
    print("=" * 50)

    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)
    (results_dir / "graphs").mkdir(exist_ok=True)

    # --- PCA Visualization ---
    pca_fig = create_3d_scatter_figure(
        pca_coords, true_labels, sentences,
        f"PCA Visualization - {domain_name}"
    )
    save_plot_as_html(pca_fig, results_dir / "pca_visualization.html")
    pca_img_path = results_dir / "graphs" / "pca_visualization.png"
    save_plot_as_png(pca_fig, pca_img_path)
    
    # --- t-SNE and Comparison Visualizations ---
    if tsne_coords is not None and default_perplexity > 0:
        # t-SNE plot
        tsne_fig = create_3d_scatter_figure(
            tsne_coords, true_labels, sentences,
            f"t-SNE Visualization (p={default_perplexity}) - {domain_name}"
        )
        save_plot_as_html(tsne_fig, results_dir / f"tsne_visualization_p{default_perplexity}.html")
        tsne_img_path = results_dir / "graphs" / f"tsne_visualization_p{default_perplexity}.png"
        save_plot_as_png(tsne_fig, tsne_img_path)

        # Comparison plot
        comparison_fig = create_comparison_view(
            pca_coords, tsne_coords, true_labels, sentences, default_perplexity
        )
        save_plot_as_html(comparison_fig, results_dir / "comparison_view.html")
    else:
        print("Skipping t-SNE and comparison visualizations as t-SNE data is not available.")


    # ========== PHASE 8: Export Results ==========
    print("\n" + "=" * 50)
    print("PHASE 8: Exporting Results")
    print("=" * 50)

    metrics = create_metrics_structure()
    metrics = add_dataset_metrics(
        metrics, n_sentences, vectors.shape[1], domain_name, groups, n_test
    )
    metrics = add_pca_metrics(metrics, pca_time, pca_variance, 3)
    
    metrics = add_tsne_metrics(
        metrics,
        default_perplexity,
        tsne_metrics.get('execution_time_sec', 0),
        tsne_metrics.get('n_iter', 0),
        tsne_metrics.get('kl_divergence', 0)
    )

    metrics = add_kmeans_metrics(metrics, silhouette, 0.0, 3, comparison)
    metrics = add_knn_metrics(
        metrics, knn_results['best_config'], knn_results['best_accuracy'],
        {c['config_name']: c['accuracy'] for c in knn_results['configurations']}
    )

    pipeline_time = time.time() - pipeline_start
    metrics = add_pipeline_metrics(metrics, pipeline_time, stage_times)

    export_metrics_json(metrics, results_dir / "performance_metrics.json")

    accuracy_df = generate_accuracy_summary(knn_results)
    export_to_csv(accuracy_df, results_dir / "knn_accuracy.csv")
    export_to_html(accuracy_df, results_dir / "knn_accuracy.html", "KNN Accuracy")

    pipeline_data = create_pipeline_results(
        sentences, vectors, true_labels, domain_name,
        kmeans_labels.tolist(), test_sentences, test_vectors, test_labels
    )
    save_dataset(pipeline_data, results_dir / "pipeline_results.json", format='json')

    # --- README Update ---
    readme_path = Path(__file__).parent / "README.md"
    image_paths_for_readme = {}
    
    # Create relative paths for markdown
    if pca_img_path:
        rel_pca_path = pca_img_path.relative_to(readme_path.parent).as_posix()
        image_paths_for_readme['pca'] = rel_pca_path
    if tsne_img_path:
        rel_tsne_path = tsne_img_path.relative_to(readme_path.parent).as_posix()
        image_paths_for_readme['tsne'] = rel_tsne_path

    update_readme(readme_path, metrics, image_paths_for_readme)

    print("\n" + generate_metrics_report(metrics))

    # ========== PHASE 9: Launch Dashboard ==========
    print("\n" + "=" * 50)
    print("PHASE 9: Launching Interactive Dashboard")
    print("=" * 50)

    print("\nStarting Dash application...")
    print("Navigate to http://127.0.0.1:8050/ in your browser")
    print("Press Ctrl+C to stop the server\n")

    from src.dash_app import run_app
    run_app(pipeline_data, debug=False)

def main():
    """Main entry point."""
    try:
        run_pipeline()
    except KeyboardInterrupt:
        print("\n\nPipeline interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
