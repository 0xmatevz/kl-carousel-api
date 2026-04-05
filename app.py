"""
Knowledge Layer – Carousel API
POST /generate  →  returns PDF binary
"""

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import io, os
from carousel import generate_carousel_bytes

app = Flask(__name__)
CORS(app)  # allow Netlify frontend to call this API

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(force=True)

    topic    = data.get("topic", "").strip()
    subtitle = data.get("subtitle", "").strip()
    signals  = data.get("signals", [])   # list of {heading, bullets: [str]}
    cta      = data.get("cta", {})       # {heading, body}

    if not topic:
        return jsonify({"error": "topic is required"}), 400
    if not signals:
        return jsonify({"error": "at least one signal is required"}), 400

    try:
        pdf_bytes = generate_carousel_bytes(topic, subtitle, signals, cta)
        return send_file(
            io.BytesIO(pdf_bytes),
            mimetype="application/pdf",
            as_attachment=True,
            download_name="kl-carousel.pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
