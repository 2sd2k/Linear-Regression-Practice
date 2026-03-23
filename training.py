# Linear Regression 

# square footages
x = [1000, 1500, 2000]
n = len(x)
# prices
y = [200000, 280000, 350000]
w = 0.1
b = 50
learning_rate = 0.0000001 

def calculate_MSE(w, b, x, y, n):
    sum = 0
    for i in range(n):
        price = (w*x[i] + b)
        squared_errors = (price - y[i])**2
        sum += squared_errors
    return sum/n

def dMSE_dw(w, b, x, y, n):
    result = 0
    for i in range(n):
        temp = (w*x[i]+b-y[i])*x[i]
        result += temp
    result = (2/n)*result
    return result

def dMSE_db(w, b, x, y, n):
    result = 0
    for i in range(n):
        temp = (w*x[i]+b-y[i])
        result += temp
    result = (2/n)*result
    return result
        
def gradient_descent(w, b, x, y, n, learning_rate):
    for i in range(1000):
        dw = dMSE_dw(w, b, x, y, n)
        db = dMSE_db(w, b, x, y, n)
        w = w - learning_rate * dw
        b = b - learning_rate * db
        if i % 100 == 0:
            print(f"Step {i}: MSE = {calculate_MSE(w, b, x, y, n):.2f}, w = {w:.4f}, b = {b:.4f}")
    return w, b

w, b = gradient_descent(w, b, x, y, n, learning_rate)
print(f"\nFinal: w = {w:.4f}, b = {b:.4f}")
print(f"Prediction for 1200 sqft: {w*1200 + b:.0f}")

