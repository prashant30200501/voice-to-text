import queue
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer

q = queue.Queue()

model = Model("model")
recognizer = KaldiRecognizer(model, 16000)

def callback(indata, frames, time, status):
    if status:
        print(status)

    q.put(bytes(indata))

print("Listening...")
print("Speak clearly.")
print("Press Ctrl+C to stop.")

try:
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):
        while True:
            data = q.get()

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())

                if result["text"]:
                    print("You said:", result["text"])

                    with open("transcript.txt","a",encoding ="utf-8")as file:
                        file.write(result["text"]+"\n")

except KeyboardInterrupt:
    print("\nStopped listening.")