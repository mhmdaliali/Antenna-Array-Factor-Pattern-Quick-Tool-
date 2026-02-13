# Planar Array Factor - Radiation Pattern Visualization

An interactive Python tool for visualizing the radiation pattern of planar antenna arrays. This tool calculates and displays the array factor in both XZ and YZ planes with real-time parameter adjustment.

## Features

- **Interactive visualization** of array factor radiation patterns
- **Dual-plane display**: XZ plane (φ = 0°) and YZ plane (φ = 90°)
- **Real-time parameter adjustment** using sliders
- **Configurable array parameters**:
  - Number of elements (Nx, Ny)
  - Element spacing (dx, dy) in wavelengths
- **Polar plots** with normalized gain in dB scale
- **Full 360° pattern** display with custom angular labels

## Requirements

- Python 3.x
- NumPy
- Matplotlib

## Installation

Install the required dependencies:

```bash
pip install numpy matplotlib
```

## Usage

Run the script:

```bash
python array_factor_pattern.py
```

The interactive window will open with:
- Two polar plots showing radiation patterns
- Four sliders to adjust array parameters
- Information panel displaying current configuration

### Controls

| Parameter | Range | Description |
|-----------|-------|-------------|
| **Nx** | 1 - 16 | Number of antenna elements along x-axis |
| **Ny** | 1 - 16 | Number of antenna elements along y-axis |
| **dx** | 0.1λ - 2.0λ | Element spacing along x-axis (in wavelengths) |
| **dy** | 0.1λ - 2.0λ | Element spacing along y-axis (in wavelengths) |

Simply move the sliders to see how the radiation pattern changes in real-time.

## Array Configuration

- **Array plane**: XY plane
- **Nx elements**: Distributed along x-axis with spacing dx
- **Ny elements**: Distributed along y-axis with spacing dy
- **Amplitude taper**: None (uniform amplitude)
- **Phase steering**: None (no phase differences in feed)

## Theory

The array factor for a planar array is calculated using:

```
AF(θ,φ) = Σ Σ exp[jk(x_mn·sin(θ)·cos(φ) + y_mn·sin(θ)·sin(φ))]
         m n
```

Where:
- `k = 2π/λ` is the wavenumber
- `(x_mn, y_mn)` is the position of element (m,n)
- `θ` is the elevation angle
- `φ` is the azimuth angle

## Plot Convention

- **θ = 0°**: Zenith (top of polar plot)
- **Angular direction**: Clockwise
- **Labels**: 0°, 90°, 180°, -90° positioned clockwise
- **Gain scale**: 0 to -40 dB (normalized)

## Example Configurations

### Broadside Array
- Nx = 8, Ny = 8
- dx = 0.5λ, dy = 0.5λ
- Result: Narrow main beam with low side lobes

### End-fire Configuration
- Nx = 16, Ny = 1
- dx = 0.25λ, dy = 0.5λ
- Result: Directional pattern along x-axis

### Wide Spacing (Grating Lobes)
- Nx = 4, Ny = 4
- dx = 1.5λ, dy = 1.5λ
- Result: Multiple main lobes (grating lobes appear)

## Applications

- Antenna array design and analysis
- Beamforming visualization
- Understanding the effects of element spacing
- Educational tool for electromagnetics courses
- Phased array antenna optimization

## Output

The tool displays:
- **Left plot**: XZ plane radiation pattern (φ = 0°)
- **Right plot**: YZ plane radiation pattern (φ = 90°)
- **Info panel**: Current array configuration including total elements and array dimensions

## Notes

- Patterns are shown in dB scale for better visualization of side lobes
- The calculation assumes ideal isotropic antenna elements
- No mutual coupling between elements is considered
- Edge effects are not included in the model

## License

MIT License - Feel free to use and modify for your projects.

## Contributing

Contributions, issues, and feature requests are welcome!

## Author

Created for antenna array analysis and educational purposes.

---

**Tip**: Try starting with dx = dy = 0.5λ and Nx = Ny = 4, then experiment with different spacing to observe grating lobes appearing when spacing exceeds one wavelength.
