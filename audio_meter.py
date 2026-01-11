import sys
import time
import math
import queue
import numpy as np
import sounddevice as sd

#-------------------------
# User-tunable settings
#-------------------------
SAMPLE_RATE = 48000
CHANNELS = 1
BLOCKSIZE = 256             # Smaller = lower latency, but higher CPU risk
METER_HZ = 20               # How often we print (20 Hz feels "live")
CLIP_THRESH = 0.99          # Warn before true clip (1.0)

#-------------------------
# Runtime state
#-------------------------
audio_q = queue.Queue(maxsize=32)
gain = 1.0

def dbfs(x: float) -> float:
    # avoid log(0)
    x = max(x, 1e-12)
    return 20.0 * math.log10(x)

def audio_callback(indata, frames, time_info, status):
    # This runs in the real-time audio thread: keep it fast.
    if status:
        # Dropout/overflow/underflow info
        # Don't print here (printing can cause dropouts). Push a marker instead.
        pass

    # Copy to avoid referencing internal buffer after callback returns
    try:
        audio_q.put_nowait(indata.copy())
    except queue.Full:
        # If queue is full, we drop a block (better than stalling the callback.)
        pass

def main():
    global gain

    # Pick an input device if needed:
    # print(sd.query_devices())
    # sd.default.device = (input_device_index, output_device_index)

    sd.default.samplerate = SAMPLE_RATE
    sd.default.channels = CHANNELS

    print("Running audio meter.")
    print("Controls: '[' gain down | ']' gain up | 'q' quit")
    print(f"Fs={SAMPLE_RATE} Hz, block={BLOCKSIZE}, channels={CHANNELS}\n")

    # For simple key reading without Enter
    try:
        import termios, tty
        has_raw = True
    except ImportError:
        has_raw = False

    last_print = 0.0
    rms_smooth = 0.0
    alpha = 0.2 # smoothing factor for RMS display

    with sd.InputStream(callback=audio_callback, blocksize=BLOCKSIZE, dtype="float32"):
        start = time.time()

        if has_raw:
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            tty.setcbreak(fd)

        try:
            while True:
                now = time.time()
                # Non-blocking keyboard
                if sys.stdin in select_readable():
                    c = sys.stdin.read(1)
                    if c == 'q':
                        break
                    elif c == '[':
                        gain = max(0.0, gain * 0.89125)     # -1 dB step
                    elif c == ']':
                        gain = min(64.0, gain * 1.12202)    # +1 dB step

                # Pull all available blocks (don't assume we get one per loop)
                blocks = []
                while True:
                    try:
                        blocks.append(audio_q.get_nowait())
                    except queue.Empty:
                        break

                if blocks:
                    x = np.concatenate(blocks, axis=0).astype(np.float32)
                    x = x[:, 0] if x.ndim > 1 else x    # mono

                    # Apply software gain
                    y = x * gain

                    peak = float(np.max(np.abs(y)))
                    rms = float(np.sqrt(np.mean(y * y)))

                    # Smooth RMS for nicer display
                    rms_smooth = (1 - alpha) * rms_smooth + alpha * rms

                    clip = peak >= 1.0
                    warn = peak >= CLIP_THRESH

                # Print at a steady meter rate
                if (now - last_print) >= (1.0 / METER_HZ):
                    last_print = now

                    # If no audio yet, show placeholders
                    if 'peak' not in locals ():
                        print("\rWaiting for audio... ", end="")
                        continue

                    rms_db = dbfs(rms_smooth)
                    peak_db = dbfs(peak)
                    gain_db = 20.0 * math.log10(max(gain, 1e-12))

                    flags = []
                    if warn:
                        flags.append("WARN")
                    if clip:
                        flags.append("CLIP!")

                    flag_str = (" [" + ",".join(flags) + "]") if flags else ""
                    print(
                        f"\rGain: {gain_db:+6.1f} dB | RMS: {rms_db:7.1f} dBFS | Peak: {peak_db:7.1f} dBFS{flag_str}    ",
                        end=""
                    )
                    
        finally:
            if has_raw:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            print("\nDone.")
                
def select_readable():
    # Cross-platform-ish nonblocking stdin check
    try:
        import select
        r, _, _ = select.select([sys.stdin], [], [], 0)
        return r
    except Exception:
        return []

if __name__ == "__main__":
    main()
