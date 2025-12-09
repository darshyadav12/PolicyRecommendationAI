import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.tree import DecisionTreeClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline

class PolicyRecommendationAI:
    def __init__(self):
        self.analyzer = SentimentIntensityAnalyzer()
        self.classifier = self.build_classifier()

    def build_classifier(self):
    # Define a simple pipeline with TF-IDF vectorizer and Decision Tree Classifier
        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('clf', DecisionTreeClassifier(random_state=42))
        ])
    # Dummy data for demonstration
        data = {
            'Issue': ['A majority of people do not have access to proper education', ' The condition of government Hospitals is bad in India ', 'Employment not available to all'],
            'Sentiment': ['positive', 'negative', 'neutral'],
            'Policy_Category': ['Ensuring equitable access to quality education for all, fostering lifelong learning and holistic development.', 'Providing accessible, affordable, and comprehensive healthcare services to promote well-being and ensure equitable health outcomes for all citizens', 'Equal opportunity and fair treatment for all.']
        }
        df = pd.DataFrame(data)
        # Train the classifier
        pipeline.fit(df['Issue'], df['Policy_Category'])
        return pipeline


    def read_excel_data(self, file_path):
        try:
            df = pd.read_excel(file_path)
            return df['Issue'].tolist()
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")
            return []
        except Exception as e:
            print(f"An error occurred while reading the Excel file: {str(e)}")
            return []

    def analyze_issues(self, issues_data):
        analyzed_issues = []
        for issue in issues_data:
            # Check if issue is a string
            if isinstance(issue, str):
                sentiment_scores = self.analyzer.polarity_scores(issue)
                if sentiment_scores['compound'] >= 0.05:
                    sentiment = 'positive'
                elif sentiment_scores['compound'] <= -0.05:
                    sentiment = 'negative'
                else:
                    sentiment = 'neutral'
                analyzed_issues.append((issue, sentiment))
            else:
                print(f"Issue '{issue}' is not a string. Skipping sentiment analysis.")
        return analyzed_issues


    def generate_policy_recommendations(self, analyzed_issues):
        print("\nPolicy Recommendations:")
        for issue, sentiment in analyzed_issues:
            # Predict policy category using the classifier
            predicted_category = self.classifier.predict([issue])[0]
            print(f"Issue: {issue} (Sentiment: {sentiment})")
            print(f"- Policy Recommendation: {predicted_category}")

    def process_excel_and_recommend_policy(self, file_path):
        issues_data = self.read_excel_data(file_path)
        if issues_data:
            analyzed_issues = self.analyze_issues(issues_data)
            self.generate_policy_recommendations(analyzed_issues)

if __name__ == "__main__":
    ai = PolicyRecommendationAI()
    file_path = "Responses.xlsx" 
    ai.process_excel_and_recommend_policy(file_path)


