# Combined Snakemake pipeline (Participant 1 + Participant 2)
# Run everything with: snakemake --cores 1

MAGIC_RAW = "data/telescope_data.csv"
GWTC1_RAW = "data/GWTC-1-confident.csv"
H1_RAW = "data/H-H1_LOSC_4_V2-1126259446-32.hdf5"
L1_RAW = "data/L-L1_LOSC_4_V2-1126259446-32.hdf5"

rule all:
    input:
        # Participant 1 outputs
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
        # Participant 2 outputs
        "results/tables/metrics.csv",
        "results/chirp.wav",
        "results/figures/waveforms.png",
        "results/figures/spectrogram.png",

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

rule dsp:
    input:
        h1=H1_RAW,
        l1=L1_RAW,
        script="src/dsp.py",
    output:
        "results/tables/metrics.csv",
    shell:
        "python src/dsp.py"

rule sonify:
    input:
        h1=H1_RAW,
        l1=L1_RAW,
        dsp="src/dsp.py",
        script="src/sonify.py",
    output:
        "results/chirp.wav",
    shell:
        "python src/sonify.py"

rule plots:
    input:
        h1=H1_RAW,
        l1=L1_RAW,
        metrics="results/tables/metrics.csv",
        dsp="src/dsp.py",
        script="src/plot.py",
    output:
        "results/figures/waveforms.png",
        "results/figures/spectrogram.png",
    shell:
        "python src/plot.py"
