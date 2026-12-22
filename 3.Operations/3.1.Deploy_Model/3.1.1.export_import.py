import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def save_prediction_graph(bmi, filename="graph.png"):
    """Load the deployed model, predict Target from BMI and save the graph as an image."""
    loaded_model = pickle.load(open("my_saved_model_v1.sav", "rb"))
    testing_data = pd.read_csv(
        "../../2.Model_Development/2.4.Model_Testing_and_Validation/2.4.1.testing_data.csv"
    )
    x = np.array(testing_data["BMI"]).reshape(-1, 1)
    y = np.array(testing_data["Target"])

    predict = np.array([bmi]).reshape(1, -1)
    result = loaded_model.predict(predict)

    plt.plot(x, loaded_model.predict(x))
    plt.scatter(x, y, marker="x", c="r")
    plt.scatter(predict, result, marker="D", c="r", zorder=10, s=100)
    plt.title("Diabetes Disease Progress")
    plt.ylabel("Target")
    plt.xlabel("BMI")
    plt.savefig(filename)
    plt.close()
    return result[0]


if __name__ == "__main__":
    print(save_prediction_graph(30))
