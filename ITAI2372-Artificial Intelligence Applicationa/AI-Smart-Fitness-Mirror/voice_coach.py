"""
Offline Windows text-to-speech helper for AI Smart Fitness Mirror.

Install with:
    .\.venv\Scripts\python.exe -m pip install pyttsx3

If pyttsx3 is unavailable, the dashboard still works without spoken feedback.
"""
import queue
import threading
import time

try:
    import pyttsx3
    VOICE_AVAILABLE = True
    VOICE_IMPORT_ERROR = None
except Exception as exc:
    pyttsx3 = None
    VOICE_AVAILABLE = False
    VOICE_IMPORT_ERROR = str(exc)

_speech_queue = queue.Queue(maxsize=3)
_worker_started = False
_worker_lock = threading.Lock()
_last_message = ""
_last_spoken_at = 0.0
_COOLDOWN_SECONDS = 8.0


def voice_status():
    if VOICE_AVAILABLE:
        return "Voice coaching: Ready"
    return "Voice coaching: Install pyttsx3 to enable"


def _speech_worker():
    """Run speech engine on one background thread."""
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.setProperty("volume", 0.9)

        while True:
            message = _speech_queue.get()
            try:
                if message is None:
                    break
                engine.say(message)
                engine.runAndWait()
            finally:
                _speech_queue.task_done()
    except Exception:
        # Speech failure must never stop camera processing.
        return


def speak_feedback(message):
    """Queue a short cue, suppressing repeats during the cooldown."""
    global _worker_started, _last_message, _last_spoken_at

    if not VOICE_AVAILABLE or not message:
        return False

    clean_message = str(message).strip()
    if not clean_message:
        return False

    now = time.monotonic()
    if now - _last_spoken_at < _COOLDOWN_SECONDS:
        return False

    # Avoid speaking long visibility/status messages repeatedly.
    if len(clean_message) > 120:
        clean_message = clean_message[:117].rstrip() + "..."

    with _worker_lock:
        if not _worker_started:
            threading.Thread(target=_speech_worker, daemon=True).start()
            _worker_started = True

    try:
        # Discard an old pending cue if the queue is full.
        if _speech_queue.full():
            try:
                _speech_queue.get_nowait()
                _speech_queue.task_done()
            except queue.Empty:
                pass
        _speech_queue.put_nowait(clean_message)
        _last_message = clean_message
        _last_spoken_at = now
        return True
    except queue.Full:
        return False
