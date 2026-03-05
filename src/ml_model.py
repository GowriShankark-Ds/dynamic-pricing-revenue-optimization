from sklearn.linear_model import LinearRegression
from src.data_generation import generate_data

def train_model():
    # Generate synthetic data
    data = generate_data(1000)

    # Features → price, competitor_price, season
    X = data[['price', 'competitor_price', 'season']]
    y = data['demand']

    # Train Linear Regression model
    model = LinearRegression()
    model.fit(X, y)

    return model