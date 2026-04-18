from statsmodels.tsa.arima.model import ARIMA

def train_model(series):
    model = ARIMA(series, order=(5,1,0))
    return model.fit()

def forecast(model, steps=30):
    return model.forecast(steps=steps)