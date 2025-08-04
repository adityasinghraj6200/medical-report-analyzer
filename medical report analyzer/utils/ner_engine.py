import spacy

# Load scientific model for medical terminology
try:
    nlp = spacy.load("en_core_web_sm")  # Swap with en_core_sci_sm if needed
except OSError:
    # If model not found, try to download it
    try:
        import subprocess
        subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"], check=True)
        nlp = spacy.load("en_core_web_sm")
    except:
        nlp = None

def extract_entities(text):
    if nlp is None:
        return {"ERROR": ["spaCy model not available. Please install with: python -m spacy download en_core_web_sm"]}
    
    doc = nlp(text)
    results = {}
    for ent in doc.ents:
        results.setdefault(ent.label_, []).append(ent.text)
    return results
