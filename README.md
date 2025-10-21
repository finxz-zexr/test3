# Plato's Divided Line Paradox - Manim Animation

A comprehensive Manim animation visualizing the geometric proof that B = C in Plato's Divided Line from Republic Book VI.

## Overview

This animation demonstrates a 2,400-year-old philosophical puzzle through rigorous mathematical proof, showing that the middle two sections of Plato's Divided Line (πίστις/belief and διάνοια/mathematical reasoning) must be equal in length.

## Requirements

- Python 3.7+
- Manim Community Edition v0.17.0 or higher
- LaTeX distribution (for mathematical notation)

## Installation

### Install Manim Community Edition

```bash
# On Ubuntu/Debian
sudo apt update
sudo apt install build-essential python3-dev libcairo2-dev libpango1.0-dev ffmpeg

# Install manim via pip
pip install manim

# On macOS (using Homebrew)
brew install py3cairo ffmpeg
pip install manim

# On Windows
# Install Python, then:
pip install manim
# Install ffmpeg from https://ffmpeg.org/download.html
```

### Install LaTeX (required for math rendering)

```bash
# On Ubuntu/Debian
sudo apt install texlive texlive-latex-extra texlive-fonts-extra texlive-latex-recommended texlive-science

# On macOS
brew install --cask mactex

# On Windows
# Download and install MiKTeX from https://miktex.org/download
```

## Rendering the Animation

### Render All Scenes (Recommended)

To render the complete animation with all scenes:

```bash
manim -pqh divided_line_proof.py
```

This will render all scenes in high quality (1080p) and play them when complete.

### Render Individual Scenes

You can also render individual scenes:

```bash
# Title card
manim -pqh divided_line_proof.py TitleCard

# Main proof
manim -pqh divided_line_proof.py DividedLineProof

# End card
manim -pqh divided_line_proof.py EndCard
```

### Quality Options

- `-ql`: Low quality (480p) - fast rendering for testing
- `-qm`: Medium quality (720p)
- `-qh`: High quality (1080p) - recommended
- `-qk`: 4K quality (2160p) - for production

### Other Useful Flags

- `-p`: Preview the animation after rendering
- `-s`: Render only the last frame (useful for debugging)
- `-a`: Render all scenes in the file
- `--format=gif`: Output as GIF instead of MP4

## Animation Structure

The animation consists of three main scenes:

1. **TitleCard**: Introduction with title and credits
2. **DividedLineProof**: The main proof with 9 phases:
   - Setup: The Divided Line with segments A, B, C, D
   - Given Proportion: A:B = C:D
   - Componendo: Transformation using Euclid V.18
   - Alternatio (First): Transformation using Euclid V.16
   - Alternatio (Second): Applied to original proportion
   - Key Insight: Both results equal B/D
   - Algebraic Manipulation: Deriving CB = AD
   - Conclusion: Proving C = B
   - Visual Summary: Philosophical significance
3. **EndCard**: Q.E.D. and citations

## Customization

### Color Scheme

The animation uses ancient Greek-inspired colors defined at the top of the file:

- `EIKASIA_COLOR`: Earth brown for εἰκασία (images)
- `PISTIS_COLOR`: Sand/clay for πίστις (belief)
- `DIANOIA_COLOR`: Deep blue for διάνοια (reasoning)
- `NOESIS_COLOR`: Deep indigo for νόησις (intellection)
- `ACCENT_COLOR`: Gold accents
- `TEXT_COLOR`: Dark blue-gray for text

You can modify these colors in the file.

### Timing

Adjust `self.wait()` durations in each phase to change pacing. Default is optimized for comprehension.

## Output

Rendered videos will be saved to:
```
media/videos/divided_line_proof/1080p60/
```

## Estimated Render Time

- Low quality (-ql): ~2-3 minutes
- High quality (-qh): ~5-10 minutes
- 4K quality (-qk): ~15-20 minutes

Times vary based on system specifications.

## Troubleshooting

### LaTeX Errors

If you encounter LaTeX errors, ensure you have the required packages:
```bash
sudo apt install texlive-latex-extra texlive-fonts-extra
```

### Font Issues

If Greek characters don't render properly, install Greek fonts:
```bash
sudo apt install fonts-dejavu fonts-noto
```

### FFmpeg Not Found

Ensure FFmpeg is installed and in your PATH:
```bash
# Test
ffmpeg -version
```

## Mathematical Background

This proof uses two key theorems from Euclid's Elements, Book V:

- **V.16 (Alternatio)**: If a/b = c/d, then a/c = b/d
- **V.18 (Componendo)**: If a/b = c/d, then (a+b)/b = (c+d)/d

## Philosophical Context

Plato's Divided Line (Republic 509d-511e) represents different levels of reality and knowledge:
- **A (εἰκασία)**: Images, shadows - imagination
- **B (πίστις)**: Physical objects - belief
- **C (διάνοια)**: Mathematical objects - reasoning
- **D (νόησις)**: Forms, the Good - pure intellection

The paradox: If we divide the line such that A:B = C:D (each realm subdivided in the same ratio), then mathematically B must equal C, suggesting that belief and mathematical reasoning occupy equal epistemological space.

## Credits

- **Plato**: Original philosophical framework (Republic, ~380 BCE)
- **Euclid**: Geometric theorems (Elements, ~300 BCE)
- **Manim Community**: Animation framework
- **Animation**: Created with Claude Code (2025)

## License

This educational animation is provided for academic and philosophical study.

## References

1. Plato. *Republic*. Book VI, 509d-511e.
2. Euclid. *Elements*. Book V, Definitions and Propositions 16, 18.
3. Denyer, N. "The Divided Line and the Golden Section." *Ancient Philosophy* 27.1 (2007): 77-94.
4. Pritchard, P. "Plato's Philosophy of Mathematics." *Philosophical Review* 103.4 (1994).
