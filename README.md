How to create/activate venv
	Create the venv
		python3 -m venv .venv --system-site-packages

	Activate the venv
		source .venv/bin/activate

	You'll know it worked when your prompt shows:
		(.venv) jacob@raspberrypi:~/visualizer $

How to install dependencies
	System packages (one-time, outside pip)
		sudo apt update
		sudo apt install -y python3-matplotlib python3-pil python3-tk

	Python packages (inside venv)
		pip install --upgrade pip
		pip install sounddevice numpy

	Verification
		python -c "import numpy, sounddevice, matplotlib, PIL; print('✅ all dependencies OK')"
	
How to run each script
	List audio devices
		python src/list_devices.py

	Live mic input (no graphics)
		python src/live_input_print.py

	Live waveform visualization (time-domain)
		python src/waveform_live.py

SAMPLE_RATE = 44100 Hz
BLOCKSIZE = 1024 Samples
