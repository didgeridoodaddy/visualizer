==================
VISUALIZER PROJECT
==================
Audio-reactive visualization engine built around real time DSP, starting with reliable audio input and metering as the foundation for future visual and shader-based systems.


-----------------
Project Structure
-----------------

visualizer/
|-- src/			# Reusable engine modules (DSP, visuals, utils)
|   |-- list_devices.py
|   |-- live_input_print.py
|   |-- waveform_live.py
|
|-- audio_meter.py		# Week 2: standalone audio input + RMS/peak meter
|-- .venv/
|-- README.md

# Top-level scripts are for hardware validation and experiments
# src/ contains reusable components that will form the visualizer engine

-------------------------
Virtual Environment Setup
-------------------------
1. Create the venv
	python3 -m venv .venv --system-site-packages

2. Activate the venv
	source .venv/bin/activate

3. You should see:
	(.venv) jacob@raspberrypi:~/visualizer $

--------------------
Install Dependencies
--------------------
1. System packages (one-time)
	sudo apt update
	sudo apt install -y python3-matplotlib python3-pil python3-tk

2. Python packages (inside venv)
	pip install --upgrade pip
	pip install sounddevice numpy

3. Verification
	python -c "import numpy, sounddevice, matplotlib, PIL; print('✅ all dependencies OK')"
	
---------------
Running Scripts
---------------
1. List audio devices
	python src/list_devices.py

2. Live mic input (no graphics)
	python src/live_input_print.py

3. Live waveform visualization (time-domain)
	python src/waveform_live.py

----------------------
Default Audio Settings
----------------------
SAMPLE_RATE = 44100 Hz
BLOCKSIZE = 1024 Samples
