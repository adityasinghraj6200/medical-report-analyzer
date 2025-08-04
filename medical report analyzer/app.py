import json
from utils.pdf_reader import extract_text_from_pdf
from utils.ner_engine import extract_entities
# from utils.summarizer import generate_summary  # Optional

def analyze_report(file_path):
    print("[INFO] Extracting text from PDF...")
    text = extract_text_from_pdf(file_path)
    
    print("[INFO] Extracting medical entities...")
    entities = extract_entities(text)
    
    # Uncomment for summary (if summarizer installed)
    # print("[INFO] Generating summary...")
    # summary = generate_summary(text)
    # entities["SUMMARY"] = summary

    with open("output/extracted_data.json", "w") as f:
        json.dump(entities, f, indent=2)

    print("[SUCCESS] Output saved to output/extracted_data.json")

if __name__ == "__main__":
    analyze_report("data/sample_report.pdf")
