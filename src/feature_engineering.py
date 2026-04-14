def create_features(data):
    data['hour'] = data.index.hour
    data['day'] = data.index.dayofweek
    data['month'] = data.index.month

    return data