import wave
import json
from vosk import Model, KaldiRecognizer

wf = wave.open("test2.wav", "rb")

print("Channels:", wf.getnchannels())
print("Sample Width:", wf.getsampwidth())
print("Frame Rate:", wf.getframerate())

model = Model("model")
rec = KaldiRecognizer(model, wf.getframerate())

while True:
    data = wf.readframes(4000)

    if len(data) == 0:
        break

    if rec.AcceptWaveform(data):
        print(json.loads(rec.Result()))

print(json.loads(rec.FinalResult()))