import sounddevice as sd

def main():
	print("Default input device:", sd.default.device[0])
	print("Default output device:", sd.default.device[1])
	print("\nAll devices:\n")
	print(sd.query_devices())

if __name__ == "__main__":
	main()
