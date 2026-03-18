import numpy as np

class LinearRegressor():
    def __init__(self):
        self.coef_ = None   
        self.intercept_ = None
    
    def fit(self, X, y):
        # Ensure X is 1D for this simple implementation
        X = X.flatten() 
        
        xmean = X.mean()
        ymean = y.mean()
        
        # Vectorized calculation (No loops, much faster)
        numerator = np.sum((X - xmean) * (y - ymean))
        denominator = np.sum((X - xmean) ** 2)
        
        if denominator == 0:
            raise ValueError("Cannot fit: Variance of X is zero.")
            
        self.coef_ = numerator / denominator
        self.intercept_ = ymean - self.coef_ * xmean
        return self

    def predict(self, X):
        X = np.array(X) # Ensure numpy array
        # Return numpy array, not list
        return self.coef_ * X + self.intercept_ 