# 🔐 Caesar Cipher Web App

A web-based Caesar cipher tool built with Python and Flask. Type a message, choose a shift value, and encrypt or decrypt it instantly in the browser.

by faDO



![Caesar Cipher Screenshot](screenshot.png)



## Features

- Encrypt and decrypt messages with a shift of 1 to 25
- Preserves uppercase and lowercase letters
- Leaves numbers, spaces, and punctuation unchanged
- Validates the shift value and shows a clear error message
- Clean, responsive design styled with CSS

## How It Works

The Caesar cipher replaces each letter with another letter a fixed number of positions along the alphabet. For example, with a shift of 3, A becomes D and hello becomes khoor. Decryption shifts the letters back by the same amount.

## Technologies Used

- Python 3
- Flask
- HTML and CSS

## How to Run

1. Make sure Python is installed.
2. Install Flask:

<pre>pip install -r requirements.txt</pre>

3. Run the app:

<pre>python caesar_app.py</pre>

4. Open your browser and go to:

<pre>http://127.0.0.1:5001</pre>

## Project Structure

<pre>
caesar-cipher-flask/
├── caesar_app.py
├── requirements.txt
├── README.md
└── screenshot.png
</pre>

## Author

*faDO*
