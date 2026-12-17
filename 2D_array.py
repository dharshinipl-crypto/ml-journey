import numpy as np
#model*test_result
model_score=np.array([
    [0.81,0.79,0.84,0.82],#row 0 and model 1
    [0.74,0.77,0.76,0.75],#row 1 and model 2
    [0.88,0.86,0.90,0.89] #row 2and model 3
])

print(model_score.shape)#shape of array
print(np.mean(model_score,axis=1))#average of each model
print(np.max(model_score,axis=0))#highest result of each test
test2_result=model_score[:,1]#exctracting only the test2 result(i.e, column 1)
print(test2_result[test2_result>=0.80])#print the tes2_results that are >=0.80