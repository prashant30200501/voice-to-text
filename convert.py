from pydub import AudioSegment

audio = AudioSegment.from_wav("test.wav")

audio = audio.set_frame_rate(16000)

audio.export("test_16k.wav", format="wav")

print("Conversion complete")