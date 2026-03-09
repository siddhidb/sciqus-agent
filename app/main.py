# # # # # # # from fastapi import FastAPI
# # # # # # # from fastapi.middleware.cors import CORSMiddleware

# # # # # # # from app.api.chat import router as chat_router
# # # # # # # from app.database.db import init_db
# # # # # # # from dotenv import load_dotenv
# # # # # # # load_dotenv()

# # # # # # # # ---------------------------------
# # # # # # # # Initialize DB
# # # # # # # # ---------------------------------
# # # # # # # init_db()

# # # # # # # # ---------------------------------
# # # # # # # # CREATE FASTAPI APP  ✅ REQUIRED
# # # # # # # # ---------------------------------
# # # # # # # app = FastAPI(
# # # # # # #     title="Agentic AI Platform",
# # # # # # #     description="ChatGPT / Perplexity-like multi-agent system",
# # # # # # #     version="1.0.0"
# # # # # # # )

# # # # # # # # ---------------------------------
# # # # # # # # CORS (for frontend later)
# # # # # # # # ---------------------------------
# # # # # # # app.add_middleware(
# # # # # # #     CORSMiddleware,
# # # # # # #     allow_origins=["*"],
# # # # # # #     allow_credentials=True,
# # # # # # #     allow_methods=["*"],
# # # # # # #     allow_headers=["*"],
# # # # # # # )

# # # # # # # # ---------------------------------
# # # # # # # # ROUTES
# # # # # # # # ---------------------------------
# # # # # # # app.include_router(chat_router, prefix="/api")

# # # # # # # # ---------------------------------
# # # # # # # # ROOT HEALTH CHECK
# # # # # # # # ---------------------------------
# # # # # # # @app.get("/")
# # # # # # # def root():
# # # # # # #     return {"status": "running", "message": "Agentic AI backend is live 🚀"}
# # # # # # # from app.api.query import router as query_router

# # # # # # # app.include_router(query_router, prefix="/api")
# # # # # # from fastapi import FastAPI
# # # # # # from fastapi.middleware.cors import CORSMiddleware
# # # # # # from dotenv import load_dotenv

# # # # # # from app.api.chat import router as chat_router
# # # # # # from app.api.query import router as query_router
# # # # # # from app.database.db import init_db
# # # # # # from app.api.query import router as query_router


# # # # # # from fastapi import FastAPI, Request
# # # # # # from fastapi.templating import Jinja2Templates
# # # # # # from fastapi.staticfiles import StaticFiles
# # # # # # app = FastAPI()
# # # # # # # Tell FastAPI where UI files are
# # # # # # templates = Jinja2Templates(directory="ui/templates")
# # # # # # app.mount("/static", StaticFiles(directory="ui/static"), name="static")
# # # # # # @app.get("/")
# # # # # # def home(request: Request):
# # # # # #     return templates.TemplateResponse(
# # # # # #         "index.html",
# # # # # #         {"request": request}
# # # # # #     )




# # # # # # load_dotenv()
# # # # # # init_db()

# # # # # # app = FastAPI(
# # # # # #     title="Agentic AI Platform",
# # # # # #     version="1.0.0"
# # # # # # )

# # # # # # app.add_middleware(
# # # # # #     CORSMiddleware,
# # # # # #     allow_origins=["*"],
# # # # # #     allow_credentials=True,
# # # # # #     allow_methods=["*"],
# # # # # #     allow_headers=["*"],
# # # # # # )

# # # # # # app.include_router(chat_router, prefix="/api")
# # # # # # app.include_router(query_router, prefix="/api")


# # # # # # @app.get("/health")
# # # # # # def health():
# # # # # #     return {"status": "running"}
# # # # # from fastapi import FastAPI, Request
# # # # # from fastapi.middleware.cors import CORSMiddleware
# # # # # from fastapi.templating import Jinja2Templates
# # # # # from fastapi.staticfiles import StaticFiles
# # # # # from dotenv import load_dotenv

# # # # # from app.api.chat import router as chat_router
# # # # # from app.api.query import router as query_router
# # # # # from app.database.db import init_db
# # # # # app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# # # # # # -------------------------------
# # # # # # App Initialization (ONLY ONCE)
# # # # # # -------------------------------
# # # # # app = FastAPI(
# # # # #     title="Agentic AI Platform",
# # # # #     version="1.0.0"
# # # # # )

# # # # # # -------------------------------
# # # # # # Middleware
# # # # # # -------------------------------
# # # # # app.add_middleware(
# # # # #     CORSMiddleware,
# # # # #     allow_origins=["*"],
# # # # #     allow_credentials=True,
# # # # #     allow_methods=["*"],
# # # # #     allow_headers=["*"],
# # # # # )

# # # # # # -------------------------------
# # # # # # UI Setup
# # # # # # -------------------------------
# # # # # templates = Jinja2Templates(directory="ui/templates")
# # # # # app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# # # # # @app.get("/")
# # # # # def home(request: Request):
# # # # #     return templates.TemplateResponse(
# # # # #         "index.html",
# # # # #         {"request": request}
# # # # #     )

# # # # # # -------------------------------
# # # # # # API Routers
# # # # # # -------------------------------
# # # # # app.include_router(chat_router, prefix="/api")
# # # # # app.include_router(query_router, prefix="/api")

# # # # # # -------------------------------
# # # # # # Health Check
# # # # # # -------------------------------
# # # # # @app.get("/health")
# # # # # def health():
# # # # #     return {"status": "running"}

# # # # # # -------------------------------
# # # # # # Startup
# # # # # # -------------------------------
# # # # # load_dotenv()
# # # # # init_db()


# # # # from dotenv import load_dotenv
# # # # load_dotenv(override=True)

# # # # from fastapi import FastAPI, Request
# # # # from fastapi.middleware.cors import CORSMiddleware
# # # # from fastapi.templating import Jinja2Templates
# # # # from fastapi.staticfiles import StaticFiles
# # # # from dotenv import load_dotenv

# # # # from app.api.chat import router as chat_router
# # # # # from app.api.query import router as query_router
# # # # from app.database.db import init_db

# # # # # -------------------------------
# # # # # CREATE APP (FIRST THING)
# # # # # -------------------------------
# # # # app = FastAPI(
# # # #     title="Agentic AI Platform",
# # # #     version="1.0.0"
# # # # )

# # # # # -------------------------------
# # # # # MIDDLEWARE
# # # # # -------------------------------
# # # # app.add_middleware(
# # # #     CORSMiddleware,
# # # #     allow_origins=["*"],
# # # #     allow_credentials=True,
# # # #     allow_methods=["*"],
# # # #     allow_headers=["*"],
# # # # )

# # # # # -------------------------------
# # # # # UI (AFTER app IS CREATED)
# # # # # -------------------------------
# # # # templates = Jinja2Templates(directory="ui/templates")
# # # # app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# # # # @app.get("/")
# # # # def home(request: Request):
# # # #     return templates.TemplateResponse(
# # # #         "index.html",
# # # #         {"request": request}
# # # #     )

# # # # # -------------------------------
# # # # # API ROUTERS
# # # # # -------------------------------
# # # # app.include_router(chat_router, prefix="/api")
# # # # # app.include_router(query_router, prefix="/api")

# # # # # -------------------------------
# # # # # HEALTH
# # # # # -------------------------------
# # # # @app.get("/health")
# # # # def health():
# # # #     return {"status": "running"}

# # # # # -------------------------------
# # # # # STARTUP
# # # # # -------------------------------
# # # # load_dotenv()
# # # # init_db()
# # # # //////////////////////////////////////////////////////////////

# # # from dotenv import load_dotenv
# # # load_dotenv(override=True)

# # # from fastapi import FastAPI, Request
# # # from fastapi.middleware.cors import CORSMiddleware
# # # from fastapi.templating import Jinja2Templates
# # # from fastapi.staticfiles import StaticFiles
# # # from app.database.company_memory import init_company_memory


# # # from app.api.chat import router as chat_router
# # # from app.database.db import init_db


# # # # -------------------------------
# # # # CREATE APP (FIRST)
# # # # -------------------------------
# # # app = FastAPI(
# # #     title="Agentic AI Platform",
# # #     description="Unified MCP-style Agentic AI (ChatGPT / Perplexity-like)",
# # #     version="1.0.0"
# # # )

# # # # -------------------------------
# # # # MIDDLEWARE
# # # # -------------------------------
# # # app.add_middleware(
# # #     CORSMiddleware,
# # #     allow_origins=["*"],  # frontend later
# # #     allow_credentials=True,
# # #     allow_methods=["*"],
# # #     allow_headers=["*"],
# # # )

# # # # -------------------------------
# # # # UI (OPTIONAL, SAFE)
# # # # -------------------------------
# # # templates = Jinja2Templates(directory="ui/templates")
# # # app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# # # @app.get("/")
# # # def home(request: Request):
# # #     return templates.TemplateResponse(
# # #         "index.html",
# # #         {"request": request}
# # #     )

# # # # -------------------------------
# # # # API ROUTERS
# # # # -------------------------------
# # # app.include_router(chat_router, prefix="/api")

# # # # -------------------------------
# # # # HEALTH
# # # # -------------------------------
# # # @app.get("/health")
# # # def health():
# # #     return {"status": "running"}

# # # # -------------------------------
# # # # STARTUP
# # # # -------------------------------
# # # @app.on_event("startup")
# # # def startup():
# # #     init_db()
# # #     init_company_memory()
# # from dotenv import load_dotenv
# # load_dotenv(override=True)

# # from fastapi import FastAPI, Request
# # from fastapi.middleware.cors import CORSMiddleware
# # from fastapi.templating import Jinja2Templates
# # from fastapi.staticfiles import StaticFiles

# # from app.database.company_memory import init_company_memory
# # from app.api.chat import router as chat_router
# # from app.database.db import init_db

# # # -------------------------------
# # # CREATE APP
# # # -------------------------------
# # app = FastAPI(
# #     title="Agentic AI Platform",
# #     description="Unified MCP-style Agentic AI (ChatGPT / Perplexity-like)",
# #     version="1.0.0"
# # )

# # # -------------------------------
# # # MIDDLEWARE
# # # -------------------------------
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["*"],
# #     allow_credentials=True,
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # # -------------------------------
# # # UI
# # # -------------------------------
# # templates = Jinja2Templates(directory="ui/templates")
# # app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# # @app.get("/")
# # def home(request: Request):
# #     return templates.TemplateResponse(
# #         "index.html",
# #         {"request": request}
# #     )

# # # -------------------------------
# # # API ROUTERS
# # # -------------------------------
# # app.include_router(chat_router, prefix="/api")

# # # -------------------------------
# # # HEALTH
# # # -------------------------------
# # @app.get("/health")
# # def health():
# #     return {"status": "running"}

# # # -------------------------------
# # # STARTUP (CORRECT PLACE)
# # # -------------------------------
# # @app.on_event("startup")
# # def startup():
# #     init_db()
# #     init_company_memory()
# from dotenv import load_dotenv
# load_dotenv(override=True)
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates

# app.mount("/static", StaticFiles(directory="app/static"), name="static")
# templates = Jinja2Templates(directory="app/templates")

# from fastapi import FastAPI, Request
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles

# from app.api.chat import router as chat_router
# from app.database.db import init_db
# from app.database.company_memory import init_company_memory

# app = FastAPI(
#     title="Agentic AI Platform",
#     version="1.0.0"
# )

# # ---------------- CORS ----------------
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ---------------- UI ----------------
# templates = Jinja2Templates(directory="ui/templates")
# app.mount("/static", StaticFiles(directory="ui/static"), name="static")

# @app.get("/")
# def home(request: Request):
#     return templates.TemplateResponse(
#         "index.html",
#         {"request": request}
#     )

# # ---------------- API ----------------
# app.include_router(chat_router, prefix="/api")

# # ---------------- HEALTH ----------------
# @app.get("/health")
# def health():
#     return {"status": "ok"}

# # ---------------- STARTUP ----------------
# @app.on_event("startup")
# def startup():
#     init_db()
#     init_company_memory()

# def save_chat(query, response):
#     cursor.execute(
#         "INSERT INTO history (query, response) VALUES (?, ?)",
#         (query, json.dumps(response))
#     )
#     conn.commit()


from dotenv import load_dotenv
load_dotenv(override=True)

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api.chat import router as chat_router
from app.database.db import init_db
from app.database.company_memory import init_company_memory

# ================================
# APP INIT
# ================================
app = FastAPI(
    title="Agentic AI Platform",
    version="1.0.0"
)

# ================================
# CORS
# ================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================================
# UI (SINGLE SOURCE OF TRUTH)
# ================================
templates = Jinja2Templates(directory="ui/templates")
app.mount("/static", StaticFiles(directory="ui/static"), name="static")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

# ================================
# API
# ================================
app.include_router(chat_router, prefix="/api")

# ================================
# HEALTH CHECK
# ================================
@app.get("/health")
def health():
    return {"status": "ok"}

# ================================
# STARTUP
# ================================
@app.on_event("startup")
def startup():
    init_db()
    init_company_memory()
