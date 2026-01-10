import sounddevice as sd
import numpy as np
import matplotlib.pyplot as plt

SAMPLE_RATE = 44100
BLOCKSIZE = 1024
CHANNELS = 1
WINDOW_BLOCKS = 20  # show last 20 blocks on screen

# Rolling buffer to display
buffer_len = BLOCKSIZE * WINDOW_BLOCKS
ring = np.zeros(buffer_len, dtype=np.float32)

def audio_callback(indata, frames, time, status):
    global ring
    if status:
        print("Status:", status)
    x = indata[:, 0].astype(np.float32)    # mono
    ring = np.roll(ring, -frames)
    ring[-frames:] = x

def main():
    print(f'I am sampling audio at {SAMPLE_RATE} Hz and processing it in chunks of {BLOCKSIZE} samples.')

    # Plot setup
    plt.ion()
    fig, ax = plt.subplots()
    t = np.arange(buffer_len) / SAMPLE_RATE
    line, = ax.plot(t,ring)
    ax.set_ylim(-1.0, 1.0)
    ax.set_xlim(t[0], t[-1])
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude")
    ax.set_title("Live Waveform (Time Domain)")

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=BLOCKSIZE,
        channels=CHANNELS,
        callback=audio_callback,
    ):
        while plt.fignum_exists(fig.number):
            line.set_ydata(ring)
            fig.canvas.draw()
            fig.canvas.flush_events()
            plt.pause(0.01)

if __name__ == "__main__":
    main()
