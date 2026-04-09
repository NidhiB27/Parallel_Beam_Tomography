# Parallel Beam Tomographic Reconstruction

A simplified implementation of **computed tomography (CT) image reconstruction** using filtered backprojection (FBP). The project simulates parallel-beam X-ray data acquisition, applies frequency-domain filtering, and reconstructs cross-sectional images from sinogram data.

## Overview

The pipeline follows the classical FBP workflow:

| Step | Description |
|------|-------------|
| **1. Forward Projection** | Simulates CT data acquisition by rotating a known sample image and computing line integrals (sum projections) at 301 equidistant angles over 360°, producing a sinogram. The sampling strategy depends on user requirements. |
| **2. Ramp Filtering** | Applies a Ram-Lak (ramp) filter in Fourier space to each projection in the sinogram, suppressing the blurring inherent in naive backprojection. |
| **3. Backprojection** | Smears each filtered projection back across the image plane at its corresponding angle and accumulates all contributions to reconstruct the original image. |
| **4. Unknown Sample Reconstruction** | Reconstructs a real unknown sample from a provided sinogram (`unknown_sinogram_1600.npy`) with 1,600 projections over 180°. |

## Repository Structure

```
├── main.py                               # Core functions (forward projection, filtering, backprojection)
├── parallel_beam_tomography.ipynb        # Interactive notebook
├── data/
│   ├── Head_CT_scan.jpg                  # Known head phantom sample image
│   ├── unknown_CT_scan.jpg               # Ground truth for the unknown sample
│   ├── unknown_sinogram_1600.npy         # Sinogram data for the unknown sample
│   ├── sino_backup.npy                   # Backup sinogram data
│   └── filtered_sino_backup.npy          # Backup filtered sinogram data
├── LICENSE                               # MIT License
├── .gitignore
└── Readme.md
```

## Requirements

- Python 3
- NumPy
- SciPy
- Matplotlib

Install dependencies:

```bash
pip install numpy scipy matplotlib
```

## Usage

Open the Jupyter notebook and run all cells sequentially:

```bash
jupyter notebook parallel_beam_tomography.ipynb
```

The notebook produces a 2×2 grid showing:
1. Original sample image
2. Sinogram
3. Filtered sinogram
4. Reconstructed image

## Key Concepts

- **Sinogram**: A 2D representation where each row is a 1D projection of the sample at a specific angle.
- **Ramp (Ram-Lak) Filter**: A frequency-domain filter $|f|$ that compensates for the oversampling of low frequencies during backprojection.
- **Filtered Backprojection**: The standard analytical method for CT reconstruction — filter projections, then smear them back and sum.

## Mathematical Background

The forward projection at angle $\theta$ computes line integrals:

$$p_\theta(t) = \int f(x, y) \, \delta(x\cos\theta + y\sin\theta - t) \, dx \, dy$$

Reconstruction applies the filtered backprojection formula:

$$f(x, y) = \int_0^{\pi} \left[ p_\theta * h \right](x\cos\theta + y\sin\theta) \, d\theta$$

where $h$ is the ramp filter kernel (inverse FT of $|f|$).