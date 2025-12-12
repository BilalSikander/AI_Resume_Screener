from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    # Polarity is a float within the range [-1.0, 1.0] where -1 is negative and 1 is positive
    if blob.polarity > 0.1:
        return "Positive"
    elif blob.polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Example usage:
test_text = "The new project launch went perfectly and I am excited to learn more."
sentiment = analyze_sentiment(test_text)
print(f"Text: {test_text}")
print(f"Sentiment: {sentiment}")
