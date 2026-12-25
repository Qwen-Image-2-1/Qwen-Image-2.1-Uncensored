# Qwen-Image-2.1-Uncensored — Local ComfyUI & Python Studio

**Qwen-Image-2.1-Uncensored** bundles ComfyUI graph presets, batch seed-locking helpers, and VAE/sampler configuration templates for running **Qwen-Image 2.1** locally on CUDA GPUs.

<img width="1650" height="825" alt="images1" src="https://github.com/user-attachments/assets/1ddec065-86c2-481f-b7d5-aaf9d6652da2" />

## Text-to-Image Graphs, Seed Locking and Batch Editing

Generate reproducible high-resolution stills or iterative img2img edits without losing prompt lineage across runs.

- **Reproducible Seeds**: Lock sampler, CFG, scheduler, and seed metadata inside exported JSON manifests.
- **FP8 / BF16 Presets**: Fits both 16 GB and 24 GB VRAM GPUs cleanly with tiled VAE decode.
- **Direct ComfyUI Drop-In**: Structured graphs support 7B DiT text-to-image, multi-image editing (up to 10 refs), native RGBA transparency, and 8-step **Qwen-Image-2.1-Turbo** (`PE-T2I` / `PE-I2I`).

<img width="930" height="437" alt="images2" src="https://github.com/user-attachments/assets/2feaa9be-c2bb-4276-9603-41f1051a5b37" />
<img width="4570" height="1920" alt="images3" src="https://github.com/user-attachments/assets/61049cf0-26b5-4543-b357-0a1103491a2e" />
<img width="2400" height="1350" alt="images4" src="https://github.com/user-attachments/assets/d4968aeb-4790-4b80-9134-08fc3b86391d" />

## Python 3.11+ Workflow Planner CLI

Emit deterministic Qwen-Image 2.1 render manifests with `files/qwen_image_desk/cli.py`.

<img width="678" height="452" alt="images5" src="https://github.com/user-attachments/assets/5cb5f5fe-d1f2-4929-8089-23a8ac56cf0c" />
<img width="745" height="412" alt="images6" src="https://github.com/user-attachments/assets/46d8e8e0-9b1f-4c96-afb7-b861c0b4d004" />
<img width="4570" height="1920" alt="images7" src="https://github.com/user-attachments/assets/95ccadd2-63d3-4071-801e-79c7495c59d7" />
<img width="608" height="328" alt="images8" src="https://github.com/user-attachments/assets/fda261ee-1328-4c0f-8d68-ccb026fdc213" />

### CLI Usage

```bash
python -B -m qwen_image_desk.cli plan --width 1280 --height 720 --steps 28 --seed 42
```
<img width="1280" height="720" alt="images9" src="https://github.com/user-attachments/assets/b51e32a4-4881-4555-a9ae-4b6d5b38da46" />
