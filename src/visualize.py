import matplotlib.pyplot as plt

def plot_results(y_test, predictions):
    plt.style.use('ggplot')  # Makes graph attractive

    plt.figure(figsize=(12,5))
    plt.plot(y_test.values, label='Actual', linewidth=2)
    plt.plot(predictions, label='Predicted', linestyle='--')

    plt.title("Energy Consumption Forecasting", fontsize=14)
    plt.xlabel("Time")
    plt.ylabel("Energy")

    plt.legend()
    plt.tight_layout()

    plt.savefig("images/prediction.png")  # Save for GitHub
    plt.show()