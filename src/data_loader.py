import pandas as pd

def load_data(path):
    data = pd.read_csv(path)

    # Convert to datetime
    data['Datetime'] = pd.to_datetime(data['Datetime'])

    # Set index
    data.set_index('Datetime', inplace=True)

    return data