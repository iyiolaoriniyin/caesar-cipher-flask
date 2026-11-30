from flask import Flask, request, render_template_string

app = Flask(__name__)

def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int) or isinstance(shift, bool):
        return "Shift must be an integer value."

    if shift < 1 or shift > 25:
        return "Shift must be an integer between 1 and 25."

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    if not encrypt:
        shift = -shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )
    return text.translate(table)


PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Caesar Cipher</title>
    <style>
        * { box-sizing: border-box; }

        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            font-family: "Segoe UI", Arial, sans-serif;
            background: linear-gradient(135deg, #1e3c72, #2a5298, #6a11cb);
            color: #222;
        }

        .card {
            width: 100%;
            max-width: 520px;
            background: #ffffff;
            border-radius: 16px;
            padding: 32px;
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        }

        h1 {
            margin: 0 0 6px;
            text-align: center;
            color: #1e3c72;
        }
        
        .credit {
    text-align: center;
    margin: 0 0 10px;
    font-size: 12px;
    font-style: italic;
    letter-spacing: 2px;
    text-transform: none;
    background: linear-gradient(135deg, #2a5298, #8e2de2);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    color: #2a5298; /* fallback */
}

        .subtitle {
            text-align: center;
            margin: 0 0 24px;
            color: #777;
            font-size: 14px;
        }

        label {
            display: block;
            margin: 16px 0 6px;
            font-weight: 600;
            font-size: 14px;
            color: #444;
        }

        textarea, input[type="number"] {
            width: 100%;
            padding: 12px;
            border: 2px solid #dde3ee;
            border-radius: 10px;
            font-size: 15px;
            font-family: inherit;
            transition: border-color 0.2s, box-shadow 0.2s;
        }

        textarea { resize: vertical; }

        textarea:focus, input[type="number"]:focus {
            outline: none;
            border-color: #2a5298;
            box-shadow: 0 0 0 3px rgba(42, 82, 152, 0.2);
        }

        .buttons {
            display: flex;
            gap: 12px;
            margin-top: 22px;
        }

        button {
            flex: 1;
            padding: 13px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            color: #fff;
            cursor: pointer;
            transition: transform 0.15s, box-shadow 0.15s;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 14px rgba(0, 0, 0, 0.25);
        }

        .encrypt { background: linear-gradient(135deg, #2a5298, #1e3c72); }
        .decrypt { background: linear-gradient(135deg, #8e2de2, #6a11cb); }

        .result {
            margin-top: 26px;
            padding: 16px;
            background: #f1f5fc;
            border-left: 5px solid #2a5298;
            border-radius: 10px;
        }

        .result h2 {
            margin: 0 0 8px;
            font-size: 15px;
            color: #1e3c72;
        }

        .result p {
            margin: 0;
            word-wrap: break-word;
            white-space: pre-wrap;
            font-family: Consolas, monospace;
            font-size: 16px;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>🔐 Caesar Cipher</h1>
        <p class="credit">by faDO</p>
        <p class="subtitle">Encrypt or decrypt your message</p>

        <form method="post">
            <label for="text">Message</label>
            <textarea id="text" name="text" rows="5"
                      placeholder="Type your message here...">{{ text }}</textarea>

            <label for="shift">Shift (1–25)</label>
            <input id="shift" type="number" name="shift" min="1" max="25" value="{{ shift }}">

            <div class="buttons">
                <button class="encrypt" name="action" value="encrypt">Encrypt</button>
                <button class="decrypt" name="action" value="decrypt">Decrypt</button>
            </div>
        </form>

        {% if result is not none %}
        <div class="result">
            <h2>Result</h2>
            <p>{{ result }}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    text = ""
    shift = 3
    result = None

    if request.method == "POST":
        text = request.form.get("text", "")
        action = request.form.get("action")

        try:
            shift = int(request.form.get("shift", ""))
            result = caesar(text, shift, encrypt=(action == "encrypt"))
        except ValueError:
            result = "Shift must be an integer value."

    return render_template_string(
        PAGE,
        text=text,
        shift=shift,
        result=result
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False, use_reloader=False)