def test_model_file_exists():

    import os

    assert os.path.exists(
        "models/lstm_model.keras"
    )