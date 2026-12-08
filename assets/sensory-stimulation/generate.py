"""Rebuild the two WAV files beside this script.

    python -m pip install music==2.3.0
    python generate.py

Source: https://github.com/ttm/music/blob/v2.3.0/examples/sensory_stimulation.py
"""

from pathlib import Path

import music


def main():
    sample_rate = 22050
    tone = dict(carrier_freq=220, duration=6, sample_rate=sample_rate)
    pulse = music.amplitude_modulation(modulation_freq=7, modulation_depth=1, **tone)
    binaural = music.binaural_beats(beat_freq=7, **tone)

    for filename, samples in (("amplitude-pulse.wav", pulse), ("binaural-beat.wav", binaural)):
        music.write_audio(
            samples / 16,  # Peak around -24 dBFS.
            str(Path(__file__).with_name(filename)),
            sample_rate=sample_rate,
            fades_ms=60,
            normalize=False,
        )


if __name__ == "__main__":
    main()
