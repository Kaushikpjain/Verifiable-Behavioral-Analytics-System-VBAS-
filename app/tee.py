import hashlib
import joblib
from cryptography.fernet import Fernet
import os
from typing import Dict, Any

class TEESimulator:
    """Simulates Trusted Execution Environment with remote attestation."""
    
    def __init__(self):
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        self.code_hash = self._hash_code()
    
    def _hash_code(self) -> str:
        """Hash current code for integrity."""
        code_files = ['ml_pipeline.py', 'tee.py']  # Add relevant files
        digest = hashlib.sha256()
        for f in code_files:
            if os.path.exists(f):
                with open(f, 'rb') as fd:
                    digest.update(fd.read())
        return digest.hexdigest()
    
    def attest(self, model_path: str) -> Dict[str, Any]:
        """Simulate remote attestation."""
        model_hash = self._hash_file(model_path)
        return {
            "trusted": self.code_hash == self._hash_code(),  # Re-hash for verification
            "code_hash": self.code_hash,
            "model_hash": model_hash
        }
    
    def _hash_file(self, path: str) -> str:
        digest = hashlib.sha256()
        with open(path, 'rb') as f:
            digest.update(f.read())
        return digest.hexdigest()
    
    def encrypt_data(self, data: bytes) -> bytes:
        return self.cipher.encrypt(data)
    
    def decrypt_data(self, enc_data: bytes) -> bytes:
        return self.cipher.decrypt(enc_data)

