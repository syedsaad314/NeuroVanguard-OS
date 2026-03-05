import socket

class Security:
    @staticmethod
    def run_audit():
        target, vectors = "127.0.0.1", {22: "SSH", 80: "HTTP", 443: "HTTPS", 3306: "DB"}
        active = []
        for port, name in vectors.items():
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.01)
            if s.connect_ex((target, port)) == 0: active.append(f"{name}:{port}")
            s.close()
        return active