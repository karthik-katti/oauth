# file: oidc_auth_server.py
from fastapi import FastAPI, Form, Request, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import secrets, urllib.parse

app = FastAPI(title="Mini OIDC Auth Server")

# Serve static HTML (your login page)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# In-memory stores (replace with DB/Redis in production)
auth_codes = {}   # code → client_id
sessions = {}     # session_id → username

CLIENTS = {
    "demo-client": {
        "redirect_uri": "http://localhost:8001/callback",  # ChatGPT callback in your case
    }
}


@app.get("/authorize", response_class=HTMLResponse)
async def authorize(request: Request,
    client_id: str,
    redirect_uri: str,
    state: str,
    response_type: str = "code",
):
    """Step 1: User lands here with client_id, redirect_uri, etc."""
    if client_id not in CLIENTS:
        raise HTTPException(400, "unknown client")
    client = CLIENTS[client_id]
    if redirect_uri != client["redirect_uri"]:
        raise HTTPException(400, "redirect_uri mismatch")

    # Show login form (simple username/password)
    return templates.TemplateResponse("login.html", {"request": request, "client_id": client_id, "redirect_uri": redirect_uri, "state": state})


@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...),
    client_id: str = Form(...),
    redirect_uri: str = Form(...),
    state: str = Form(...),
):
    """Step 2: User posts credentials."""
    # ⚠️ Demo authentication logic — replace with real check
    if username != "alice" or password != "wonderland":
        raise HTTPException(401, "invalid credentials")

    # Generate one-time authorization code
    code = secrets.token_urlsafe(16)
    auth_codes[code] = {"client_id": client_id, "username": username}

    # Redirect back to ChatGPT callback (or RP redirect_uri)

    redirect_url = f"{"https://chatgpt.com/connector_platform_oauth_redirect"}?code={code}&state={urllib.parse.quote(state)}"
    return RedirectResponse(url=redirect_url, status_code=302)


@app.post("/token")
async def token(grant_type: str = Form(...), code: str = Form(...), client_id: str = Form(...)):
    """Step 3: RP exchanges code for token."""
    data = auth_codes.pop(code, None)
    if not data or data["client_id"] != client_id:
        raise HTTPException(400, "invalid code")
    # Create dummy access_token
    access_token = secrets.token_urlsafe(24)
    return {"access_token": access_token, "token_type": "bearer", "username": data["username"]}


@app.post("/oauth2/token")
async def oauth_token(request: Request):
    # Extract data from the form-encoded request

    form_data = await request.form()
    grant_type = form_data.get("grant_type")
    code = form_data.get("code")
    client_id = form_data.get("client_id")
    code_verifier = form_data.get("code_verifier")

    if grant_type != "authorization_code":
        return {"error": "unsupported_grant_type"}, 400

# ----------------------------------------------------
# TODO: YOUR CUSTOM LOGIC GOES HERE
#
# 1. Validate the 'code' and optionally the 'code_verifier' (PKCE).
# 2. Find the user_id associated with this validated 'code'.
# 3. Look up that user's permanent API key from your database.
#
# user_api_key = my_db.get_api_key(user_id)
#
# ----------------------------------------------------

# For this example, we'll just hardcode it.
    user_api_key = "MY_USER_PERMANENT_API_KEY_123456789"
    scope = "read write"
# Return the API key as the 'access_token'
    access_token = secrets.token_urlsafe(32)
    token_response = {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": 7776000,  # 90 days (or however long you want)
        "scope": scope
    }
    print("response :", token_response)

    return token_response
