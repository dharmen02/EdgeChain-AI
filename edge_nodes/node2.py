import numpy as np
from models.model_utils import train_local_model

def generate_data(samples=200):
  X = np.random.randn(samples, 5)
  y = (X[:, 2] - X[:, 3] > 0).astype(int)
  return X, y

def train_node():
  X, y = generate_data()
  model = train_local_model(X, y)
  return model
