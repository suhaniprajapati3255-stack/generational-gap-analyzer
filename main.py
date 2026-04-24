from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import joblib
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from textblob import TextBlob
import re
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# ULTIMATE HYBRID ENGINE: DATASET & KNOWLEDGE BASE (2025 UPDATED)
# ---------------------------------------------------------

# Global translation model (FLAN-T5-small is fast and very smart)
translator_model = None
translator_tokenizer = None

def get_translator():
    global translator_model, translator_tokenizer
    if translator_model is None:
        try:
            model_name = "google/flan-t5-small"
            translator_tokenizer = AutoTokenizer.from_pretrained(model_name)
            translator_model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        except Exception as e:
            print(f"Model Error: {e}")
            return None, None
    return translator_model, translator_tokenizer

# UNIVERSAL SLANG & EMOJI KNOWLEDGE MAP (150+ Data Points)
GEN_SLANG_MAP = {
    # --- GEN ALPHA (2024-2025) ---
    "6-7": "a nonsensical call-and-response phrase",
    "aura": "powerful vibes",
    "aura points": "respect points",
    "aura farming": "performing actions to appear cool",
    "brain rot": "low-quality digital content consumption",
    "fanum tax": "stealing a portion of a friend's food",
    "skibidi": "funny(weird)",
    "sigma": "independent(successful)",
    "ohio": "weird(awkward)",
    "mewing": "technique to sharpen the jawline",
    "mogging": "being physically more attractive than others",
    "looksmaxxing": "maximizing physical appearance",
    "locking in": "focusing intensely on a task",
    "unc": "out-of-touch person",
    "we're so back": "feeling of success returning",
    "it's so over": "feeling of complete failure",
    "rizz": "ability to attract others",
    "gyatt": "an exclamation of surprise",
    "sigma male": "independent leader",
    "npc": "follows the crowd",
    "skibidi toilet": "a surreal internet meme character",
    "preppy": "trendy style",
    "tweaking": "acting crazy or hyper",
    "pookie": "a term of endearment",

    
    # --- GEN Z (Mainstream & Professional) ---
    "ate": "did something flawlessly",
    "delulu": "delusional",
    "glaze": "over-complimenting someone insincerely",
    "it's giving": "it exudes a certain vibe",
    "main character energy": "acting with extreme confidence",
    "opps": "opposition ",
    "sus": "suspicious ",
    "cap": "a lie",
    "no cap": "for real",
    "fr": "for real",
    "bussin": "extremely good ",
    "slay": "doing an excellent job",
    "lowkey": "slightly ",
    "highkey": "obviously ",
    "rent free": "something you can't stop thinking about",
    "tea": "gossip",
    "ghosting": "cutting off communication suddenly",
    "simp": "someone who does too much for their crush",
    "stan": "an obsessed fan",
    "clown": "someone acting foolishly",
    "crash out": "losing temper",
    "motion": "having success",
    "periodt": "end of discussion",
    "bet": "I agree",
    
    # --- MILLENNIAL (Classic & Digital) ---
    "adulting": "performing responsible grown-up tasks",
    "on fleek": "perfectly executed",
    "squad goals": "the ideal group of friends",
    "yolo": "you only live once",
    "blessed": "grateful",
    "goals": "something to aspire to",
    "basic": "unoriginal / overly mainstream",
    "extra": "dramatic",
    "lit": "exciting",
    "fam": "close friends/family",
    "doggo": "a cute dog",
    "smol": "small and cute",
    "bae": "before anyone else",
    "turnt": "excited",
    
    # --- GEN X & TRADITIONAL (Reference) ---
    "whatever": "I don't care",
    "talk to the hand": "I am not listening to you",
    "as if": "that is unlikely",
    "da bomb": "excellent",
    "phat": "very good",
    "wicked": "impressive",
    "rad": "impressive",
    "word up": "I agree",
    "bogus": "unfair",
    "my bad": "my mistake",
    "chill out": "relax",
    
    # --- EMOJIS & SYMBOLS ---
    "😎": "cool",
    "💀🎈": "lowkey / quiet excitement",
    "💀": "hilarious",
    "😭": "very funny",
    "🔥": "amazing",
    "🤡": "foolish",
    "🧢": "a lie",
    "💯": "absolutely",
    "🐐": "greatest of all time",
    "💅": "confidently sassy",
    "🗿": "sigma",
    "🚩": "warning sign",
    "🫡": "respect to you",
    "✨": "aesthetic",
    "🫵": "you",
    "🙏": "thank you",
    "🫠": "embarrassed",
    "🧠": "very smart",
    "👁️👄👁️": "shocked",
    "🤝": "I agree",
    "📈": "success is increasing",
    "📉": "failure is increasing",
    "🐍": "untrustworthy",
    "🤐": "lips are sealed",
    "🥳": "celebration",
    "🤫🧏": "too busy being handsome to talk",
    "🧿": "protect from bad vibes",
    "🍳": "let them cook",
    "🗣️": "speaking the truth",
    "🥶": "cold vibe",
}

# ---------------------------------------------------------
# CORE API LOGIC
# ---------------------------------------------------------

class MessageInput(BaseModel):
    text: str

@app.post("/predict")
async def predict(input_data: MessageInput):
    # 1. GENERATION DETECTION (Machine Learning pkl)
    detector_model = joblib.load("generation_model.pkl")
    detector_vectorizer = joblib.load("generation_vectorizer.pkl")
    
    # SMART CHECK: Is it just emojis?
    emoji_pattern = r'^[\s\d\W\U00010000-\U0010ffff]+$'
    is_pure_emoji = bool(re.match(emoji_pattern, input_data.text.strip()))
    
    if is_pure_emoji:
        pred = "Universal / Symbol"
        confidence = 100
    else:
        vec = detector_vectorizer.transform([input_data.text])
        pred = detector_model.predict(vec)[0]
        probs = detector_model.predict_proba(vec)[0]
        confidence = int(max(probs) * 100)
    
    # 3. HYBRID TRANSLATION ENGINE
    is_traditional = any(g in pred for g in ["Traditional", "Formal", "Old", "Standard"])
    
    if is_traditional:
        explanation = "This message is already written in formal or traditional language and does not require translation."
    else:
        # A: Dictionary-First Replacement (Precision)
        processed_text = input_data.text.lower()
        sorted_keys = sorted(GEN_SLANG_MAP.keys(), key=len, reverse=True)
        
        for slang in sorted_keys:
            meaning = GEN_SLANG_MAP[slang]
            # Use regex for whole-word matching to avoid "apple" -> "ap charisma"
            if any(char in slang for char in "😎💀😭🔥🤡🧢💯🐐💅🗿🚩🫡✨🫵🙏🫠🧠👁️👄👁️🤝📈📉🐍🤐🥳🗣️🥶🤔🎀🔋🤫🧏🧿🍳🎈"):
                processed_text = processed_text.replace(slang, f" {meaning} ")
            else:
                pattern = r'\b' + re.escape(slang) + r'\b'
                processed_text = re.sub(pattern, f" {meaning} ", processed_text)
        
        # B: AI Smoothing (Grammar & Tone)
        current_model, current_tokenizer = get_translator()
        if current_model:
            try:
                # Instruction to rewrite professionally
                prompt = f"Professional English Translation: {processed_text}"
                inputs = current_tokenizer(prompt, return_tensors="pt")
                
                outputs = current_model.generate(
                    **inputs, 
                    max_new_tokens=100,
                    repetition_penalty=2.5,
                    num_beams=5,
                    early_stopping=True
                )
                
                explanation = current_tokenizer.decode(outputs[0], skip_special_tokens=True).strip()
                
                # CLEANING LAYER: Strip AI conversational filler
                prefixes_to_remove = [
                    "professional english translation", 
                    "professional english",
                    "here is a formal version",
                    "the translation is",
                    "translation",
                    "in formal english",
                    "standard english translation",
                    "standard english"
                ]
                
                final_output = explanation.lower().replace(":", "").strip()
                for p in prefixes_to_remove:
                    if final_output.startswith(p):
                        final_output = final_output.replace(p, "").strip()
                
                # AGGRESSIVE ECHO SHIELD: Block prompt repeats
                is_echo = any(word in final_output for word in ["translation", "professional english", "standard english"])
                if not final_output or (len(final_output.split()) < 3 and is_echo):
                    explanation = processed_text.capitalize()
                else:
                    explanation = final_output.capitalize()
            except:
                explanation = processed_text.capitalize()
        else:
            explanation = processed_text.capitalize()

    # 4. TONE ANALYSIS (Slang-Aware)
    # We analyze the EXPLANATION because it contains standard English words
    # Plus we add manual checks for strong slang terms
    manual_sentiment = 0.0
    lower_input = input_data.text.lower()
    
    # Manual mood boosts
    positive_slang = ["bussin", "w", "rizz", "fire", "slay", "goated", "ate", "motion", "aura"]
    negative_slang = ["l", "cooked", "mid", "chopped", "sus", "opps", "crash out", "bogus"]
    
    if any(s in lower_input for s in positive_slang): manual_sentiment += 0.5
    if any(s in lower_input for s in negative_slang): manual_sentiment -= 0.5
    
    # Use TextBlob on the professional explanation for better accuracy
    blob = TextBlob(explanation)
    final_sentiment = blob.sentiment.polarity + manual_sentiment
    
    if final_sentiment > 0.15:
        tone = "Positive / Enthusiastic"
    elif final_sentiment < -0.15:
        tone = "Negative / Critical"
    else:
        tone = "Neutral / Formal"

    return {
        "generation": pred,
        "confidence": f"{confidence}%",
        "tone": tone,
        "explanation": explanation
    }

# Serve the static files
app.mount("/", StaticFiles(directory="static", html=True))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")