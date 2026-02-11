import time
import hashlib
import json

class Block:
  def __init__(self, index, data, previous_hash):
    self.index = index
    self.timestamp = time.time()
    self.data = data
    self.previous_hash = previous_hash
    self.hash = self.compute_hash()

  def compute_hash(self):
    block_string = json.dumps({
      "index": self.index,
      "timestamp": self.timestamp,
      "data": self.data,
      "previous_hash": self.previous_hash
    }, sort_keys=True).encode()

    return hashlib.sha256(block_string).hexdigest()
