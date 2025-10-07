from transformers import pipeline 

from transformers import pipeline
import torch
summarizer_pipeline = pipeline(
    "summarization", 
    model="facebook/bart-large-cnn",
    device=-1  # Force CPU
)


def summarize_text(text):
    if not text or len(text) < 50:
        return "Not enough content to summarize."
    result = summarizer_pipeline(text, max_length=100, min_length=30, do_sample=False)
    return result[0]['summary_text']