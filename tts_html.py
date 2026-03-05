from datetime import datetime

def generate_html(summaries):
    date = datetime.now().strftime("%Y-%m-%d")
    filename = f"briefings/briefing_{date}.html"
    with open(filename, "w") as file:
        file.write("<html><body>")
        for category, summary in summaries.items():
            file.write(f"<h2>{category}</h2><p>{summary}</p>")
        file.write("""
            <script>
                const synth = window.speechSynthesis;
                const text = document.body.innerText;
                const utterance = new SpeechSynthesisUtterance(text);
                synth.speak(utterance);
            </script>
        """)
        file.write("</body></html>")
    return filename