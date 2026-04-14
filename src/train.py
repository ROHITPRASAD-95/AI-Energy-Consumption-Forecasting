from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor

def train_model(data):
    X = data[['hour', 'day', 'month']]
    y = data['Energy']

    # Split (IMPORTANT: no shuffle for time series)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = MLPRegressor(hidden_layer_sizes=(64, 64), max_iter=500, random_state=42)
    model.fit(X_train, y_train)

    return model, X_test, y_test