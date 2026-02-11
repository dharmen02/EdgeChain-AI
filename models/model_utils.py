import hashlib
import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression

def train_local_model(X, y):
  model = LogisticRegression()
  model.fit(X, y)
  return model

def get_model_weights(model):
  return model.coef_, model.intercept_

def set_model_weights(model, coef, intercept):
  model.coef_ = coef
  model.intercept_ = intercept
  return model

def hash_model(model):
  serialized = pickle.dumps(model)
  return hashlib.sha256(serialized).hexdigest()
