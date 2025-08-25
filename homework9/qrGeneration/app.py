from flask import Flask, request
import requests
import base64
import urllib.parse

app = Flask(__name__)

def get_html_template(qr_code=None, text=""):
    return f'''
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Генератор QR-кодів</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            text-align: center;
            color: #333;
            margin-bottom: 30px;
        }}
        .form-group {{
            margin-bottom: 20px;
        }}
        label {{
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }}
        input[type="text"] {{
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            box-sizing: border-box;
        }}
        input[type="text"]:focus {{
            border-color: #4CAF50;
            outline: none;
        }}
        button {{
            background-color: #4CAF50;
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            width: 100%;
        }}
        button:hover {{
            background-color: #45a049;
        }}
        .qr-result {{
            margin-top: 30px;
            text-align: center;
        }}
        .qr-image {{
            max-width: 200px;
            margin: 20px auto;
            border: 1px solid #ddd;
            padding: 10px;
            background: white;
        }}
        .text-preview {{
            margin-top: 10px;
            padding: 10px;
            background-color: #f8f9fa;
            border-radius: 5px;
            word-break: break-all;
        }}
        .error {{
            color: red;
            text-align: center;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Генератор QR-кодів</h1>
        
        <form method="POST">
            <div class="form-group">
                <label for="text">Введіть текст для QR-коду:</label>
                <input type="text" id="text" name="text" value="{text}" placeholder="Введіть текст, URL або будь-яку інформацію..." required>
            </div>
            <button type="submit">Згенерувати QR-код</button>
        </form>

        {f'''
        <div class="qr-result">
            <h2>Ваш QR-код:</h2>
            <div class="qr-image">
                <img src="{qr_code}" alt="QR Code" style="max-width: 150px; height: auto;">
            </div>
            <div class="text-preview">
                <strong>Текст:</strong> {text}
            </div>
        </div>
        ''' if qr_code else ''}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def qr_generator():
    qr_code = None
    text = ""
    error = None
    
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        
        if text:
            try:

                encoded_text = urllib.parse.quote(text)
                

                api_url = f'https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={encoded_text}'
                

                response = requests.get(api_url, timeout=10)
                response.raise_for_status()
                

                qr_base64 = base64.b64encode(response.content).decode('utf-8')
                qr_code = f"data:image/png;base64,{qr_base64}"
                
            except requests.exceptions.RequestException as e:
                error = f"Помилка при генерації QR-коду: {str(e)}"
                print(error)
            except Exception as e:
                error = f"Неочікувана помилка: {str(e)}"
                print(error)
    
    html_content = get_html_template(qr_code, text)
    if error:

        html_content = html_content.replace('</form>', f'</form><div class="error">{error}</div>')
    
    return html_content

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)