import math
import os
import struct
import wave

out_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'audio', 'ambient.wav')
os.makedirs(os.path.dirname(out_path), exist_ok=True)

framerate = 44100
duration = 8
amplitude = 12000

with wave.open(out_path, 'wb') as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(framerate)

    frames = []
    for i in range(int(framerate * duration)):
        t = i / framerate
        base = (
            0.35 * math.sin(2 * math.pi * 220 * t)
            + 0.2 * math.sin(2 * math.pi * 330 * t)
            + 0.12 * math.sin(2 * math.pi * 440 * t * 0.5)
        )
        envelope = 0.35 + 0.2 * math.sin(2 * math.pi * 0.15 * t)
        sample = int(amplitude * base * envelope)
        frames.append(struct.pack('<h', sample))

    wav_file.writeframes(b''.join(frames))

print(out_path)
