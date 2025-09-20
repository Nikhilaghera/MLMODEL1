import pickle
with open("linear_regression.pkl","wb") as file:
    pickle.dump(model, file)