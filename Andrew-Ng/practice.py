import numpy as np
import math
x = np.array([1.0,2.0])
y = np.array([300,500])
def model_output(w,b):
    m = x.shape[0]
    f_wb = np.zeros(m)
    for i in range(m):
        f_wb[i] = w*x[i] + b
    return f_wb
# print(model_output(200,100))

def compute_cost(x,y,w,b):
    m = x.shape[0]
    cost_sum = 0
    for i in range(m):
        f_wb =w*x[i] + b
        cost =(f_wb - y[i])**2
        cost_sum = cost_sum+cost
        total_cost =(1/(2*m))*cost_sum
    return total_cost
# print(compute_cost(x,y,200,100))

def compute_gradient(x,y,w,b):
    m = x.shape[0]
    dj_dw = 0
    dj_db = 0
    for i in range(m):
        f_wb = w*x[i]+b
        dj_dw_i = (f_wb - y[i])*x[i]
        dj_db_i = f_wb - y[i]
        dj_dw +=dj_dw_i
        dj_db +=dj_db_i
    dj_dw = dj_dw/m
    dj_db = dj_db/m
    return dj_dw, dj_db
# print(compute_gradient(x,y,200,100))

def gradient_descent(x, y, w_in, b_in, alpha, num_iters, cost_function, gradient_function):
    
    J_history = []                   # Cost history store karne ke liye
    p_history = []                   # Parameters history
    b = b_in                         # b initialize
    w = w_in                         # w initialize
    
    for i in range(num_iters):       # Step 1: Loop (num_iters times)
        
        dj_dw, dj_db = gradient_function(x, y, w, b)   # Step 2: Derivatives nikalo
        
        b = b - alpha * dj_db        # Step 3: b update
        w = w - alpha * dj_dw        # Step 4: w update
        
        if i < 100000:               # Step 5: History save
            J_history.append(cost_function(x, y, w, b))
            p_history.append([w, b])
        
        if i % math.ceil(num_iters/10) == 0:   # Step 6: Har 10% pe print
            print(f"Iteration {i}: Cost {J_history[-1]}")
    
    return w, b, J_history, p_history   # Step 7: Return sab kuch

w_in = 200
b_in = 100
num_iters = 10000
alpha = 1.0e-2      # 0.01 (sahi learning rate)

w_final, b_final, J_hist, p_hist = gradient_descent(
    x, y, w_in, b_in, alpha, 
    num_iters, compute_cost, compute_gradient
)
