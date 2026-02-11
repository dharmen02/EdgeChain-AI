import numpy as np
from models.model_utils import get_model_weights, set_model_weights

def federated_average(models):
  coefs = []
  intercepts = []

  for model in models:
    coef, intercept = get_model_weights(model)
    coefs.append(coef)
    intercepts.append(intercept)

  avg_coef = np.mean(coefs, axis=0)
  avg_intercept = np.mean(intercepts, axis=0)

  global_model = models[0]
  global_model = set_model_weights(global_model, avg_coef, avg_intercept)

  return global_model
