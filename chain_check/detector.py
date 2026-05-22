class ChainDetector:
    @staticmethod
    def check_status(address: str):
        # Simulasi deteksi status wallet
        if address.startswith("0x") and len(address) == 42:
            return {"address": address, "status": "Active", "network": "EVM"}
        return {"address": address, "status": "Invalid", "network": "Unknown"}
