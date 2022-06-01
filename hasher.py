import hashlib
import hmac
import secrets


class Hasher:
    @staticmethod
    def md5(data):
        return hashlib.md5(data.encode()).hexdigest()

    @staticmethod
    def sha256(data):
        return hashlib.sha256(data.encode()).hexdigest()

    @staticmethod
    def sha512(data):
        return hashlib.sha512(data.encode()).hexdigest()

    @staticmethod
    def hmac_sha256(key, data):
        return hmac.new(key.encode(), data.encode(), hashlib.sha256).hexdigest()

    @staticmethod
    def generate_token(length=32):
        return secrets.token_hex(length)
