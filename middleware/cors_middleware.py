from fastapi.middleware.cors import CORSMiddleware

def setup_cors(app):
    
    origin = [
        "http://localhost:3000",   # React local
        "http://localhost:5173",   # Vite
        "http://localhost:8080",   # Flutter web
        "http://127.0.0.1:5500",   # static HTML
        "*",                        #all origins
    ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins = origin,
        allow_credentials = True,
        allow_methods = ["*"],
        allow_headers = ["*"],
    )