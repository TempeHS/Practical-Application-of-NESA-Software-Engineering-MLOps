import pickle
import numpy as np

filename = "my_saved_model_v1.sav"

loaded_model = pickle.load(open(filename, "rb"))
predict = np.array([30]).reshape(1, -1)
result = loaded_model.predict(predict)
print(result[0])
