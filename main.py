from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.feature_engineering import create_features
from src.train import train_model
from src.evaluate import evaluate_model
from src.visualize import plot_results

def main():
    print("🔄 Loading data...")
    data = load_data('data/energy_dataset_350_rows.csv')

    print("🧹 Preprocessing...")
    data = preprocess_data(data)

    print("⚙️ Feature Engineering...")
    data = create_features(data)

    print("🤖 Training Model...")
    model, X_test, y_test = train_model(data)

    print("📊 Evaluating Model...")
    predictions = evaluate_model(model, X_test, y_test)

    print("📈 Generating Visualization...")
    plot_results(y_test, predictions)

    print("✅ Project Completed Successfully!")

if __name__ == "__main__":
    main()