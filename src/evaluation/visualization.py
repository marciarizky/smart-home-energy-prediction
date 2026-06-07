import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# =====================================================
# 1. TRAINING HISTORY
# =====================================================

def plot_training_history(history):

    """
    Menampilkan grafik Training Loss vs Validation Loss
    """

    plt.figure(figsize=(10, 5))

    plt.plot(
        history['loss'],
        label='Training Loss'
    )

    plt.plot(
        history['val_loss'],
        label='Validation Loss'
    )

    plt.title(
        'Training Loss vs Validation Loss'
    )

    plt.xlabel('Epoch')

    plt.ylabel('Loss')

    plt.legend()

    plt.grid(True)

    plt.show()


# =====================================================
# 2. ACTUAL VS PREDICTION
# =====================================================

def plot_prediction(
    y_true,
    y_pred,
    n_points=200
):

    """
    Menampilkan perbandingan Actual vs Prediction
    """

    plt.figure(figsize=(12, 6))

    plt.plot(
        y_true[:n_points],
        label='Actual'
    )

    plt.plot(
        y_pred[:n_points],
        label='Prediction'
    )

    plt.title(
        'Actual vs Prediction'
    )

    plt.xlabel('Time Step')

    plt.ylabel('Energy Consumption')

    plt.legend()

    plt.grid(True)

    plt.show()


# =====================================================
# 3. SCATTER ACTUAL VS PREDICTION
# =====================================================

def scatter_actual_vs_prediction(
    y_true,
    y_pred
):

    """
    Scatter Plot Actual vs Prediction
    """

    plt.figure(figsize=(8, 8))

    plt.scatter(
        y_true,
        y_pred
    )

    plt.plot(
        [min(y_true), max(y_true)],
        [min(y_true), max(y_true)]
    )

    plt.title(
        'Actual vs Prediction Scatter Plot'
    )

    plt.xlabel('Actual')

    plt.ylabel('Prediction')

    plt.grid(True)

    plt.show()


# =====================================================
# 4. RESIDUAL DISTRIBUTION
# =====================================================

def plot_residuals(
    y_true,
    y_pred
):

    """
    Distribusi error model
    """

    residuals = y_true - y_pred

    plt.figure(figsize=(8, 5))

    plt.hist(
        residuals,
        bins=30
    )

    plt.title(
        'Residual Distribution'
    )

    plt.xlabel('Error')

    plt.ylabel('Frequency')

    plt.grid(True)

    plt.show()


# =====================================================
# 5. RESIDUAL TIME SERIES
# =====================================================

def plot_residual_timeseries(
    y_true,
    y_pred,
    n_points=200
):

    """
    Visualisasi error terhadap waktu
    """

    residuals = y_true - y_pred

    plt.figure(figsize=(12, 5))

    plt.plot(
        residuals[:n_points]
    )

    plt.title(
        'Residual Error Over Time'
    )

    plt.xlabel('Time Step')

    plt.ylabel('Error')

    plt.grid(True)

    plt.show()


# =====================================================
# 6. ENERGY CONSUMPTION TREND
# =====================================================

def plot_energy_trend(df):

    """
    Trend konsumsi energi Appliances
    """

    plt.figure(figsize=(12, 5))

    plt.plot(
        df['date'],
        df['Appliances']
    )

    plt.title(
        'Energy Consumption Trend'
    )

    plt.xlabel('Date')

    plt.ylabel('Energy Consumption'
    )

    plt.grid(True)

    plt.show()


# =====================================================
# 7. CORRELATION HEATMAP
# =====================================================

def plot_correlation_heatmap(df):

    """
    Heatmap korelasi fitur
    """

    import seaborn as sns

    plt.figure(figsize=(14, 10))

    sns.heatmap(
        df.corr(numeric_only=True),
        cmap='coolwarm'
    )

    plt.title(
        'Correlation Heatmap'
    )

    plt.show()


# =====================================================
# 8. FEATURE IMPORTANCE
# =====================================================

def plot_feature_correlation(df):

    """
    Korelasi fitur terhadap target
    """

    corr = (
        df.corr(
            numeric_only=True
        )['Appliances']
        .sort_values(
            ascending=False
        )
    )

    plt.figure(figsize=(8, 10))

    corr.drop('Appliances').plot(
        kind='barh'
    )

    plt.title(
        'Feature Correlation with Appliances'
    )

    plt.xlabel('Correlation')

    plt.show()


# =====================================================
# 9. SAVE FIGURE
# =====================================================

def save_figure(
    filename
):

    """
    Menyimpan figure ke reports/figures
    """

    plt.savefig(
        filename,
        bbox_inches='tight'
    )

    print(
        f'Figure saved: {filename}'
    )