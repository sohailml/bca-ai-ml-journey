import numpy as np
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
print(compute_cost(x,y,200,100))
