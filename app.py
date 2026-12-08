from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<title>Trading Signal Scanner</title>
<style>
body { font-family: sans-serif; background: #121212; color: white; display: flex; justify-content: center; padding: 20px; }
.card { background: #1e1e1e; padding: 20px; border-radius: 8px; width: 100%; max-width: 400px; }
input, button { width: 100%; padding: 10px; margin: 10px 0; border-radius: 4px; border: none; }
button { background: #00e676; color: black; font-weight: bold; cursor: pointer; }
.signal { font-size: 24px; font-weight: bold; text-align: center; margin-top: 15px; }
.BUY { color: #00e676; } .SELL { color: #ff5252; } .WAIT { color: #ffeb3b; }
</style>
</head>
<body>
<div class="card">
<h2>Signal Scanner</h2>
<form method="POST">
<label>Close Price</label>
<input type="number" step="any" name="close" required>
<label>Fast EMA</label>
<input type="number" step="any" name="fast_ema" required>
<label>Slow EMA</label>
<input type="number" step="any" name="slow_ema" required>
<label>RSI</label>
<input type="number" step="any" name="rsi" required>
<button type="submit">Get Signal</button>
</form>
{% if signal %}
<div class="signal {{ signal }}">{{ signal }}</div>
{% endif %}
</div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    signal = None
    if request.method == 'POST':
        close = float(request.form['close'])
        fast_ema = float(request.form['fast_ema'])
        slow_ema = float(request.form['slow_ema'])
        rsi = float(request.form['rsi'])
        
        if fast_ema > slow_ema and rsi < 70:
            signal = "BUY"
        elif fast_ema < slow_ema and rsi > 30:
            signal = "SELL"
        else:
            signal = "WAIT"
            
    return render_template_string(HTML_TEMPLATE, signal=signal)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
