import threading
import webbrowser
from app_quran import app

if __name__ == "__main__":
    # buka browser otomatis 1 detik setelah server jalan
    threading.Timer(1.0, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    # jalankan Flask server
    app.run(debug=False, port=5000)