import numpy as np
import librosa
import soundfile as sf
from audiotsm import Signal, SmoothedParameter

class EchoStylizer:
    def __init__(self, sample_rate=44100, dry_wet_mix=0.5):
        self.sample_rate = sample_rate
        self.dry_wet_mix = dry_wet_mix
        self.echo_patterns = {
            "ambient": {
                "delay_range": (0.5, 2.0),  # seconds
                "decay_factor_range": (0.3, 0.7),
                "complexity_factor_range": (0.1, 0.4)
            },
            "percussive": {
                "delay_range": (0.1, 0.5),  # seconds
                "decay_factor_range": (0.5, 0.9),
                "complexity_factor_range": (0.4, 0.8)
            },
            "reverb_like": {
                "delay_range": (0.05, 0.3),  # seconds
                "decay_factor_range": (0.7, 0.95),
                "complexity_factor_range": (0.6, 0.9)
            }
        }

    def _generate_echo_params(self, genre, complexity):
        if genre not in self.echo_patterns:
            genre = "ambient" # Default to ambient if genre not found

        pattern = self.echo_patterns[genre]
        delay_sec = np.random.uniform(*pattern["delay_range"])
        decay_factor = np.random.uniform(*pattern["decay_factor_range"])
        complexity_factor = np.random.uniform(*pattern["complexity_factor_range"])

        # Adjust complexity based on user input
        complexity_factor = np.clip(complexity_factor * complexity, 0.1, 1.0)

        delay_samples = int(delay_sec * self.sample_rate)
        return delay_samples, decay_factor, complexity_factor

    def _apply_stylized_echo(self, audio_data, delay_samples, decay_factor, complexity_factor):
        if delay_samples == 0:
            return audio_data

        signal = Signal(audio_data)

        # Generate a smoothed parameter for delay time, controlled by complexity
        # This creates variations in the echo delay
        delay_param = SmoothedParameter(signal.duration * self.sample_rate, 
                                        initial_value=delay_samples, 
                                        target_value=delay_samples * (1 + complexity_factor * 0.5), 
                                        duration=signal.duration * complexity_factor)
        
        # Apply echo effect
        echoed_signal = signal.delay(delay_param, decay_factor)
        
        # Mix dry and wet signals
        mixed_signal = signal.mix(echoed_signal, self.dry_wet_mix)
        
        return mixed_signal.samples

    def process_audio(self, input_path, output_path, genre="ambient", complexity=1.0):
        try:
            audio_data, sr = librosa.load(input_path, sr=self.sample_rate)
        except Exception as e:
            print(f"Error loading audio file: {e}")
            return

        if len(audio_data.shape) > 1: # Convert stereo to mono if necessary
            audio_data = librosa.to_mono(audio_data)

        delay_samples, decay_factor, complexity_factor = self._generate_echo_params(genre, complexity)
        
        print(f"Applying echo with Genre: {genre}, Complexity: {complexity:.2f}")
        print(f"  - Delay: {delay_samples / self.sample_rate:.3f}s, Decay: {decay_factor:.3f}, Complexity Factor: {complexity_factor:.3f}")

        stylized_audio = self._apply_stylized_echo(audio_data, delay_samples, decay_factor, complexity_factor)

        try:
            sf.write(output_path, stylized_audio, self.sample_rate)
            print(f"Successfully saved stylized audio to {output_path}")
        except Exception as e:
            print(f"Error saving audio file: {e}")
