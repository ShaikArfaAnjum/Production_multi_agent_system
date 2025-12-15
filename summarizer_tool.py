class SummarizerTool:
    """Summarizes text by truncating after first 20 words."""

    def run(self, text: str):
        words = text.split()
        if len(words) <= 20:
            return text
        return " ".join(words[:20]) + "..."
