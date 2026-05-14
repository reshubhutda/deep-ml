import numpy as np

def accuracy_score(y_true, y_pred):
	count = 0
	len_ = len(y_true)
	for x,y in zip(y_true, y_pred):
		if x==y:
			count+=1
		else:
			continue
	ratio = count/len_
	return ratio