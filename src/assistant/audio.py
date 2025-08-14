from __future__ import annotations
import queue
import threading
from dataclasses import dataclass
import numpy as np
import sounddevice as sd
import soundfile as sf
import simpleaudio as sa
from typing import Optional

@dataclass
class AudioBuffer:
    sample_rate: int
    channels: int
    data: list[np.ndarray]

    def to_wav(self, path: str) -> str:
        audio = np.concatenate(self.data, axis=0) if self.data else np.empty((0, self.channels), dtype=np.float32)
        sf.write(path, audio, self.sample_rate)
        return path

class AudioIO:

    def __init__(self, sample_rate: int = 16000, channels: int = 1):
        self.sample_rate = sample_rate
        self.channels = channels
        self._q: queue.Queue[np.ndarray] = queue.Queue()
        self._buffer = AudioBuffer(sample_rate, channels, [])
        self._stream: Optional[sd.InputStream] = None
        self._recording = threading.Event()

    def _callback(self, indata, frames, time, status):
        if status:
            print(f"[AudioIO] Status: {status}")
        self._q.put(indata.copy())

    def start_recording(self):
        if self._recording.is_set():
            return
        self._buffer = AudioBuffer(self.sample_rate, self.channels, [])
        self._recording.set()
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32",
            callback=self._callback,
        )
        self._stream.start()
        threading.Thread(target=self._collect, daemon=True).start()
        print("[AudioIO] Recording started...")

    def _collect(self):
        while self._recording.is_set():
            try:
                chunk = self._q.get(timeout=0.1)
                self._buffer.data.append(chunk)
            except queue.Empty:
                continue

    def stop_recording(self) -> AudioBuffer:
        if not self._recording.is_set():
            return self._buffer
        self._recording.clear()
        if self._stream is not None:
            self._stream.stop()
            self._stream.close()
            self._stream = None
        print("[AudioIO] Recording stopped.")
        return self._buffer

    @staticmethod
    def play_wav(path: str):
        data, samplerate = sf.read(path, dtype="float32")
        audio = np.int16(data / np.max(np.abs(data)) * 32767) if np.max(np.abs(data)) > 0 else np.int16(data)
        play_obj = sa.play_buffer(audio, 1 if audio.ndim == 1 else audio.shape[1], 2, samplerate)
        play_obj.wait_done()