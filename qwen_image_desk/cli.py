import argparse
import json


def build_plan(width: int, height: int, steps: int, cfg: float, seed: int, precision: str, turbo: bool = False) -> dict:
    return {
        "model": "Qwen-Image-2.1-Turbo" if turbo else "Qwen-Image-2.1-Uncensored",
        "precision": precision,
        "resolution": f"{width}x{height}",
        "steps": 8 if turbo else max(4, min(100, steps)),
        "cfg": round(cfg, 2),
        "seed": seed,
        "tiled_vae": max(width, height) >= 1536,
        "sampler": "dpmpp_2m_sde",
        "scheduler": "karras",
    }


def main() -> int:
    p = argparse.ArgumentParser(prog="qwen-image-desk")
    sub = p.add_subparsers(dest="cmd", required=True)
    pl = sub.add_parser("plan")
    pl.add_argument("--width", type=int, default=1280)
    pl.add_argument("--height", type=int, default=720)
    pl.add_argument("--steps", type=int, default=28)
    pl.add_argument("--cfg", type=float, default=5.5)
    pl.add_argument("--seed", type=int, default=42)
    pl.add_argument("--precision", choices=["fp8", "bf16"], default="fp8")
    pl.add_argument("--turbo", action="store_true", help="Enable 8-step Qwen-Image-2.1-Turbo preset")
    a = p.parse_args()
    print(json.dumps(build_plan(a.width, a.height, a.steps, a.cfg, a.seed, a.precision, a.turbo), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
