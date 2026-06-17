from app.tee import TEESimulator
import pickle

class SecureStorage:
    """Encrypted intermediate storage."""
    
    def __init__(self):
        self.tee = TEESimulator()
    
    def store_model(self, model, name: str):
        pickled = pickle.dumps(model)
        enc = self.tee.encrypt_data(pickled)
        with open(f'models/{name}.enc', 'wb') as f:
            f.write(enc)
    
    def load_model(self, name: str):
        with open(f'models/{name}.enc', 'rb') as f:
            enc = f.read()
        dec = self.tee.decrypt_data(enc)
        return pickle.loads(dec)
