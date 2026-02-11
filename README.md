# EdgeChain AI

## Overview
EdgeChain AI is a decentralized AI governance framework for 5G edge networks.
It integrates Federated Learning with a Blockchain-based Model Registry
to ensure secure model versioning and tamper-proof AI deployment.

## Features
- Federated Learning simulation across edge nodes
- Model hashing for integrity verification
- Blockchain-based model registry
- API for training and validation

## Run Instructions
1. Install dependencies:
   pip install -r requirements.txt

2. Start server:
   python main.py

3. Train model:
   POST /train

4. View registry:
   GET /registry

5. Verify integrity:
   GET /verify
