# app.py
# ------
# Flask + TextBlob sentiment app with a single-page UI.

from flask import Flask, request, render_template_string
from textblob import TextBlob

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Sentiment Analyzer</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    :root { color-scheme: dark light; }
    body { font-family: system-ui, Arial, sans-serif; margin: 0; padding: 2rem;
           background: #0b1220; color: #e6e6e6; }
    .card { max-width: 720px; margin: 0 auto; background: #111827; padding: 1.5rem; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
    h1 { margin-top: 0; letter-spacing: .5px; }
    textarea { width: 100%; min-height: 140px; padding: .8rem; border-radius: 12px; border: 1px solid #2a3346; background: #0b1325; color: #e6e6e6; }
    button { padding: .75rem 1.1rem; border: 0; border-radius: 12px; background: #2563eb; color: #fff; font-weight: 600; cursor: pointer; }
    .row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem; }
    .pill { display: inline-block; padding: .3rem .7rem; border-radius: 999px; background: #1f2937; }
    .muted { color: #9ca3af; font-size: .95rem; }
    .result { margin-top: 1rem; padding: 1rem; border-radius: 12px; background: #0f172a; }
    footer { margin-top: 1.25rem; color: #94a3b8; font-size: .9rem; text-align: center; }
  </style>
</head>
<body>
  <div class="card">
    <h1>Sentiment Analyzer</h1>
    <p class="muted">Enter any text and get polarity and subjectivity scores. Labeling rule:
       polarity &gt; 0.05 = <span class="pill">positive</span>,
       &lt; -0.05 = <span class="pill">negative</span>,
       else <span class="pill">neutral</span>.
    </p>
    <form method="POST">
      <textarea name="text" placeholder="Type or paste your text here...">{{ text or "" }}</textarea>
      <div style="margin-top: .8rem;"><button type="submit">Analyze</button></div>
    </form>

    {% if result %}
    <div class="result">
      <div class="row">
        <div><strong>Label:</strong> <span class="pill">{{ result.label }}</span></div>
        <div><strong>Polarity:</strong> {{ "%.3f"|format(result.polarity) }}</div>
      </div>
      <div class="row">
        <div><strong>Subjectivity:</strong> {{ "%.3f"|format(result.subjectivity) }}</div>
        <div><strong>Words:</strong> {{ result.word_count }}</div>
      </div>
      <p class="muted" style="margin-top:.5rem;">Tokens: {{ result.tokens }}</p>
    </div>
    {% endif %}
    <footer>Built with Flask + TextBlob</footer>
  </div>
</body>
</html>
"""

def label_from_polarity(p):
    if p > 0.05: return "positive"
    if p < -0.05: return "negative"
    return "neutral"

@app.route("/", methods=["GET","POST"])
def index():
    text = ""
    result = None
    if request.method == "POST":
        text = (request.form.get("text") or "").strip()
        if text:
            tb = TextBlob(text)
            polarity = float(tb.sentiment.polarity)
            subjectivity = float(tb.sentiment.subjectivity)
            result = {
                "label": label_from_polarity(polarity),
                "polarity": polarity,
                "subjectivity": subjectivity,
                "word_count": len(tb.words),
                "tokens": ", ".join(tb.words[:20]) + ("..." if len(tb.words) > 20 else "")
            }
    return render_template_string(TEMPLATE, text=text, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
