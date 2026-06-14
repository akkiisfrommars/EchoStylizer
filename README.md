# Algorithmic Echo Stylizer

An AI tool that analyzes audio input and generates unique, stylized echo effects based on learned patterns from specific music genres or soundscapes. This project offers real-time audio processing and customizable echo generation.

## Features

*   Real-time audio analysis
*   Genre-based echo pattern generation
*   Adjustable echo intensity and complexity

## Setup

Install the required dependencies using pip:

```bash
pip install -r requirements.txt
```

## Usage

Run the echo stylizer from the command line.

```bash
python -m echo_stylizer.cli --input_file <input_audio_path> --output_file <output_audio_path> --genre <ambient|percussive|reverb_like> --complexity <float> --mix <float>
```

*   `--input_file`: Path to the input audio file.
*   `--output_file`: Path to save the stylized output audio file.
*   `--genre`: The target genre for echo style. Options include `ambient`, `percussive`, and `reverb_like`.
*   `--complexity`: A float value controlling the echo's complexity.
*   `--mix`: A float value controlling the mix level of the stylized echo.

## License

This project is licensed under the MIT License.
