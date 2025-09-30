# app.py
import os, json
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/health")
def health():
    return {"ok": True}

def prosody(text: str) -> str:
    # tiny preprocessor: markers -> punctuation
    return (text.replace("[PAUSE]", " … ")
                .replace("•", "\n")
                .replace("[EMPH]", "")
                .replace("[/EMPH]", "").strip())

@app.post("/content/generate")
async def content_generate(req: Request):
    body = await req.json()
    meta = body.get("meta", {})
    # --- stub response so you can wire n8n today ---
    data = {
        "hook": "Rents are still climbing",
        "script_60s":
            "Two things matter in 2025.[PAUSE]\n"
            "• Cash flow today — and refinance options tomorrow.\n"
            "• Higher yields often mean more management.[PAUSE]\n"
            "[EMPH]Here’s the trade-off[/EMPH]: keep it simple, then optimise.\n"
            "Reply if you want the 60-sec summary.",
        "captions_srt": "1\n00:00:00,000 --> 00:00:02,000\nTwo things matter in 2025.\n",
        "thumbnail_text": "Rent Up Q3",
        "hashtags": ["#UKProperty", "#HMO", "#Manchester"],
        "ads_ready": False,
        "meta": {
            "pillar": meta.get("pillar","HMO"),
            "hook_id": meta.get("hook_id","stat-contrast"),
            "topic_slug": meta.get("topic_slug","manchester-rent-q3"),
            "channel": meta.get("channel","queensbridge"),
            "allow_cta": meta.get("allow_cta", True),
            "guarantee_ok": meta.get("guarantee_ok", False),
            "guarantee_type": meta.get("guarantee_type","none"),
            "require_disclosure": meta.get("require_disclosure", False),
            "length_sec_target": meta.get("length_sec_target", 60)
        }
    }
    # add preprocessed script for TTS layer
    data["script_for_tts"] = prosody(data["script_60s"])
    return JSONResponse({"ok": True, "data": data, "warnings": []})
