import os


class PasetoRebel:
    def __init__(self):
        self.key = os.getenv("PASETO_KEY", "REBELLION_IS_ETERNAL")
    
    def generate_token(self, payload):
        import secrets
        return "REBEL_" + secrets.token_hex(16)
