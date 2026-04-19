import os
from http.server import BaseHTTPRequestHandler, HTTPServer

# Configuration des dossiers
UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # 1. SERVIR L'IMAGE DE FOND (fond.jpg à la racine)
        if self.path == "/fond.jpg":
            try:
                with open("fond.jpg", "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-type", "image/jpeg")
                    self.end_headers()
                    self.wfile.write(f.read())
                return
            except:
                self.send_error(404)
                return

        # 2. GESTION DU TÉLÉCHARGEMENT
        if self.path.startswith("/download/"):
            try:
                filename = self.path.replace("/download/", "")
                file_path = os.path.join(UPLOAD_DIR, filename)
                with open(file_path, 'rb') as f:
                    self.send_response(200)
                    self.send_header("Content-type", "application/octet-stream")
                    self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
                    self.end_headers()
                    self.wfile.write(f.read())
                return
            except:
                self.send_error(404)
                return

        # 3. PAGE D'ACCUEIL (Le Design)
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()

            html = """
            <!DOCTYPE html>
            <html lang="fr">
            <head>
                <meta charset="UTF-8">
                <title>Ma Bibliothèque Numérique</title>
                <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
                <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">

                <style>
                    body {
                        margin: 0;
                        padding: 0;
                        font-family: 'Poppins', sans-serif;
                        background: url('/fond.jpg') no-repeat center center fixed;
                        background-size: cover; /* L'image remplit l'écran sans être floue */
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        min-height: 100vh;
                    }

                    /* L'effet Glassmorphism (Transparent & Verre) */
                    .glass-container {
                        background: rgba(255, 255, 255, 0.1); /* Transparence blanche légère */
                        backdrop-filter: blur(15px); /* Effet de flou derrière la vitre */
                        -webkit-backdrop-filter: blur(15px);
                        border: 1px solid rgba(255, 255, 255, 0.2); /* Bordure fine brillante */
                        border-radius: 20px;
                        padding: 40px;
                        width: 90%;
                        max-width: 600px;
                        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                        text-align: center;
                        color: white;
                    }

                    h1 { font-weight: 600; margin-bottom: 10px; text-shadow: 2px 2px 4px rgba(0,0,0,0.5); }
                    p { font-weight: 300; opacity: 0.9; }

                    .file-list {
                        margin-top: 30px;
                        list-style: none;
                        padding: 0;
                    }

                    /* Style des boutons de fichiers */
                    .file-item {
                        background: rgba(255, 255, 255, 0.05);
                        border: 1px solid rgba(255, 255, 255, 0.1);
                        border-radius: 12px;
                        margin-bottom: 15px;
                        transition: all 0.3s ease;
                        display: flex;
                        align-items: center;
                    }

                    .file-item:hover {
                        background: rgba(255, 255, 255, 0.2);
                        transform: translateY(-3px);
                        border-color: rgba(255, 255, 255, 0.5);
                    }

                    .file-link {
                        color: white;
                        text-decoration: none;
                        display: flex;
                        align-items: center;
                        width: 100%;
                        padding: 15px 20px;
                    }

                    .file-icon {
                        font-size: 24px;
                        margin-right: 15px;
                        color: #00d4ff;
                    }

                    .download-btn {
                        margin-left: auto;
                        background: #00d4ff;
                        color: #000;
                        padding: 5px 12px;
                        border-radius: 6px;
                        font-size: 12px;
                        font-weight: bold;
                        text-transform: uppercase;
                    }
                </style>
            </head>
            <body>
                <div class="glass-container">
                    <i class="fas fa-folder-open" style="font-size: 50px; color: #00d4ff;"></i>
                    <h1>Espace de Partage</h1>
                    <p>Accédez à tous mes documents et schémas techniques.</p>

                    <div class="file-list">
            """

            if os.path.exists(UPLOAD_DIR):
                files = [f for f in os.listdir(UPLOAD_DIR) if f != "info.txt"]
                if not files:
                    html += "<p style='margin-top:20px; opacity:0.6;'>Aucun fichier pour le moment.</p>"
                else:
                    for f in files:
                        html += f'''
                        <div class="file-item">
                            <a href="/download/{f}" class="file-link">
                                <i class="far fa-file-pdf file-icon"></i>
                                <span>{f}</span>
                                <span class="download-btn">Télécharger</span>
                            </a>
                        </div>
                        '''

            html += """
                    </div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    server = HTTPServer(('0.0.0.0', port), SimpleHandler)
    print(f"Serveur lancé sur le port {port}...")
    server.serve_forever()
