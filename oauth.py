from fastapi import FastAPI

fast_app = FastAPI(title="Unified API")

@fast_app.get("/health")
async def health():
    return {"health": "OK"}

@fast_app.get("/.well-known/openid-configuration")
async def openid_configuration():
    config = {
        "issuer": "https://your-domain.com",
        "authorization_endpoint": "https://your-domain.com/oauth2/authorize",
        "token_endpoint": "https://your-domain.com/oauth2/token",
        "registration_endpoint": "https://your-domain.com/oauth2/register",
        "response_types_supported": ["code"],
        "grant_types_supported": ["authorization_code"],
        "token_endpoint_auth_methods_supported": ["none", "client_secret_post"],
        "code_challenge_methods_supported": ["S256"],
        "scopes_supported": ["openid", "profile", "email", "token"],
        "claims_supported": ["sub", "api_token"]
    }
    return config