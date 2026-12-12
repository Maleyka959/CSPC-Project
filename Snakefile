# Snakemake rules of Participant 1 (tabular data).
# Run everything with:  snakemake --cores 1

MAGIC_RAW = "data/telescope_data.csv"
GWTC1_RAW = "data/GWTC-1-confident.csv"

rule all:
    input:
        "data/processed/magic_clean.csv",
        "data/processed/gwtc1_clean.csv",
        "results/tables/table1_magic_summary.csv",
        "results/tables/table1_magic_paper.csv",
        "results/tables/table2_gwtc1_summary.csv",
        "results/tables/table2_gwtc1_paper.csv",
        "results/tables/table_magic_normality.csv",
        "results/tables/table_magic_mannwhitney.csv",
        "results/tables/table_gwtc1_correlations.csv",
        "results/tables/table_magic_classifier_metrics.csv",
        "results/tables/table_magic_threshold_sweep.csv",
        "results/tables/table_magic_feature_importance.csv",
        "results/figures/fig1_magic_distributions.pdf",
        "results/figures/fig2_gwtc1_masses_snr.pdf",

rule tabular:
    input:
        magic=MAGIC_RAW,
        gwtc1=GWTC1_RAW,
        code=["src/io_tabular.py", "src/stats_models.py",
              "src/plots_tabular.py", "src/ml_classification.py",
              "src/tabular_pipeline.py"],
    output:
        "data/processed/magic_clean.csv",
        "data/processed/gwtc1_clean.csv",
        "results/tables/table1_magic_summary.csv",
        "results/tables/table1_magic_paper.csv",
        "results/tables/table2_gwtc1_summary.csv",
        "results/tables/table2_gwtc1_paper.csv",
        "results/tables/table_magic_normality.csv",
        "results/tables/table_magic_mannwhitney.csv",
        "results/tables/table_gwtc1_correlations.csv",
        "results/tables/table_magic_classifier_metrics.csv",
        "results/tables/table_magic_threshold_sweep.csv",
        "results/tables/table_magic_feature_importance.csv",
        "results/figures/fig1_magic_distributions.pdf",
        "results/figures/fig2_gwtc1_masses_snr.pdf",
    shell:
        "python -m src.tabular_pipeline --magic {input.magic} --gwtc1 {input.gwtc1}"
