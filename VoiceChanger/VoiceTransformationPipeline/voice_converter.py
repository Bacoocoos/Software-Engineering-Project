import numpy as np


class VoiceConverter:
    """Applies lightweight effects to recorded mono audio."""

    EFFECTS = ("Normal", "Deep", "High Pitch", "Robot", "Echo")

    def __init__(self, isActive=False, conversionQuality="Standard"):
        self.isActive = isActive
        self.conversionQuality = conversionQuality

    def startConvert(self):
        self.isActive = True

    def stopConvert(self):
        self.isActive = False

    @staticmethod
    def _fit_length(samples, length):
        if len(samples) == length:
            return samples
        if len(samples) == 0:
            return np.zeros(length, dtype=np.float32)
        old_positions = np.linspace(0, 1, num=len(samples))
        new_positions = np.linspace(0, 1, num=length)
        return np.interp(new_positions, old_positions, samples).astype(np.float32)

    def convert(self, input, voice, audioOutput):
        if not self.isActive or input is None:
            return None

        samples = np.asarray(input, dtype=np.float32).flatten()
        if samples.size == 0 or not np.all(np.isfinite(samples)):
            return None

        sample_rate = audioOutput.sampleRate
        effect_name = voice.getEffectType() if hasattr(voice, "getEffectType") else voice.getCharacterName()
        time = np.arange(samples.size, dtype=np.float32) / sample_rate

        audioOutput.playbackSampleRate = sample_rate
        if effect_name == "Normal":
            converted = samples.copy()
        elif effect_name == "Deep":
            # Playing the same samples at a lower sample rate lowers pitch
            # and lengthens playback, similar to slowing a tape recording.
            audioOutput.playbackSampleRate = int(sample_rate * 0.80)
            converted = samples.copy()
        elif effect_name == "High Pitch":
            # Playing at a higher sample rate raises pitch and shortens playback.
            audioOutput.playbackSampleRate = int(sample_rate * 1.25)
            converted = samples.copy()
        elif effect_name == "Robot" or effect_name == "Char A":
            carrier = np.sin(2 * np.pi * 85.0 * time)
            converted = samples * carrier
        elif effect_name == "Echo":
            delay = int(0.22 * sample_rate)
            converted = samples.copy()
            if delay < samples.size:
                converted[delay:] += 0.42 * samples[:-delay]
                if delay * 2 < samples.size:
                    converted[delay * 2:] += 0.18 * samples[:-delay * 2]
        elif effect_name == "Char B":
            converted = samples * (0.65 + 0.35 * np.sin(2 * np.pi * 18.0 * time))
        else:
            raise ValueError(f"Unknown voice effect: {effect_name}")

        # Prevent clipping while preserving the relative shape of the effect.
        peak = float(np.max(np.abs(converted))) if converted.size else 0.0
        if peak > 1.0:
            converted = converted / peak

        converted = converted.astype(np.float32)
        audioOutput.audio = converted
        audioOutput.isValid = True
        return converted
