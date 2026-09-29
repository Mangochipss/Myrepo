TejeroMachineLearning = [ ("Supervised", "Decision tree",),
                          ("Supervised", "Random forest"),
                          ("Unsupervised", "K-means"),
                          ("Unsupervised", "Gaussian mixture model") ]

print("Learning Type", TejeroMachineLearning[0][0])

for item in TejeroMachineLearning:
    if item [0] == "Supervised":
       print(item[1])


print(" ")
print("Learning Type", TejeroMachineLearning[2][0])

for item in TejeroMachineLearning:
    if item [0] == "Unsupervised":
       print(item[1])
       