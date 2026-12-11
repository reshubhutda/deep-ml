def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    loss = [abs(i - j)**2 for i, j in zip(forecast, actual)]
    return (sum(loss)/len(loss))**2