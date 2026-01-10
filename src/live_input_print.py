import sounddevice as sd
import numpy as np

SAMPLE_RATE = 44100     # X Hz
BLOCKSIZE = 1024        # N samples per chunk
CHANNELS = 1

def audio_callback(indata, frames, time, status):
    if status:
        print("Status:", status)
    # indata shape: (frames, channels)
    rms = np.sqrt(np.mean(indata**2))
    print(f"Sampling at {SAMPLE_RATE} Hz, processing chunks of {frames} samples | RMS={rms:.5f}")

def main():
    print(f"Starting stream: {SAMPLE_RATE} Hz, blocksize={BLOCKSIZE}, channels={CHANNELS}")
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=BLOCKSIZE,
        channels=CHANNELS,
        callback=audio_callback,
    ):
        print("Mic streaming... press Ctrl+C to stop.")
        while True:
            sd.sleep(1000)

if __name__ == "__main__":
    main()
