def preprocess_data(data):
    # Resample hourly
    data = data.resample('h').mean()

    # Fill missing values
    data = data.ffill()

    return data