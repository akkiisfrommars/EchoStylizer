import argparse
from echo_stylizer.core import EchoStylizer

def main():
    parser = argparse.ArgumentParser(description="Algorithmic Echo Stylizer")
    parser.add_argument("input_file", help="Path to the input audio file.")
    parser.add_argument("output_file", help="Path to save the stylized output audio file.")
    parser.add_argument("--genre", default="ambient", choices=["ambient", "percussive", "reverb_like"], help="The musical genre to base the echo patterns on.")
    parser.add_argument("--complexity", type=float, default=1.0, help="Controls the complexity and variation of the echo effect (0.1 to 2.0).")
    parser.add_argument("--mix", type=float, default=0.5, help="Dry/Wet mix level (0.0 for dry, 1.0 for wet).")
    parser.add_argument("--sr", type=int, default=44100, help="Sample rate for processing.")

    args = parser.parse_args()

    stylizer = EchoStylizer(sample_rate=args.sr, dry_wet_mix=args.mix)
    stylizer.process_audio(args.input_file, args.output_file, args.genre, args.complexity)

if __name__ == "__main__":
    main()
