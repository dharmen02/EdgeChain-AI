from fastapi import FastAPI
from edge_nodes.node1 import train_node as train_node1
from edge_nodes.node2 import train_node as train_node2
from edge_nodes.federated import federated_average
from models.model_utils import hash_model
from blockchain.registry import ModelRegistry

app = FastAPI()
registry = ModelRegistry()

@app.post("/train")
def train_federated():
  model1 = train_node1()
  model2 = train_node2()

  global_model = federated_average([model1, model2])
  model_hash = hash_model(global_model)

  metadata = {
    "model_version": f"v{len(registry.chain)}",
    "model_hash": model_hash,
    "node_count": 2
  }

  registry.register_model(metadata)

  return {
    "message": "Model trained and registered",
    "model_hash": model_hash
  }

@app.get("/registry")
def get_registry():
  return registry.chain

@app.get("/verify")
def verify_registry():
  return {"valid": registry.verify_chain()}
