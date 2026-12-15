# === Stage 43: Буфер журнала ===
# Project: CropRotation
class LogBuffer:
    def __init__(self, max_size=20):
        self.max_size = max_size
        self.messages = []

    def add(self, message):
        self.messages.append(message)
        if len(self.messages) > self.max_size:
            del self.messages[0]

    def __len__(self):
        return len(self.messages)

    def peek(self):
        return self.messages[-1] if self.messages else None

    def clear(self):
        self.messages.clear()


def log_event(buffer, event_type, details):
    message = f"[{event_type}] {details}"
    buffer.add(message)
    return message


def format_summary(buffer):
    if not buffer.messages:
        return "Log buffer is empty."
    return "Last messages:\n" + "\n".join(buffer.messages)
