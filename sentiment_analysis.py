import pandas as pd
from textblob import TextBlob

# Load reviews
df = pd.read_csv("flynas_reviews.csv")

# Sentiment function
def get_sentiment(text):
    try:
        polarity = TextBlob(str(text)).sentiment.polarity

        if polarity > 0:
            return "Positive"
        elif polarity < 0:
            return "Negative"
        else:
            return "Neutral"

    except:
        return "Neutral"

# Apply sentiment analysis
df["sentiment"] = df["review_text"].apply(get_sentiment)

# Save output
df.to_csv("flynas_sentiment_output.csv", index=False)

# Show counts
print("\nSentiment Summary:")
print(df["sentiment"].value_counts())

print("\nAnalysis Complete!")