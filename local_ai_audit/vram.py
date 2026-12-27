def estimate_vram_gb(params_b: float, bits: int = 4, context_k: int = 8) -> float:
    weights_gb = params_b * (bits / 8.0)
    kv_gb = 0.08 * context_k * (params_b / 8.0)
    return round((weights_gb + kv_gb) * 1.15, 2)
