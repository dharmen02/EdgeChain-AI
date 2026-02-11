from blockchain.block import Block

class ModelRegistry:
  def __init__(self):
    self.chain = [self.create_genesis_block()]

  def create_genesis_block(self):
    return Block(0, "GENESIS_MODEL", "0")

  def latest_block(self):
    return self.chain[-1]

  def register_model(self, metadata):
    new_block = Block(
      index=len(self.chain),
      data=metadata,
      previous_hash=self.latest_block().hash
    )
    self.chain.append(new_block)

  def verify_chain(self):
    for i in range(1, len(self.chain)):
      curr = self.chain[i]
      prev = self.chain[i - 1]

      if curr.hash != curr.compute_hash():
        return False
      if curr.previous_hash != prev.hash:
        return False

    return True
