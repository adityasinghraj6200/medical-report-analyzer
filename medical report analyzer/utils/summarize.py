def generate_summary(text):
    try:
        from transformers import pipeline
        summarizer = pipeline("summarization")
        return summarizer(text, max_length=120, min_length=30, do_sample=False)[0]["summary_text"]
    except ImportError:
        return "Summary generation requires transformers library. Please install with: pip install transformers"
    except Exception as e:
        return f"Error generating summary: {str(e)}"
