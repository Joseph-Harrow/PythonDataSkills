import pandas as pd
import random
import matplotlib.pyplot as plt

#Take csv data and split into data dictionary and labels dictionary
df = pd.read_csv("KNNAlgorithmDataset.csv")
normalized_df=df.drop(df.columns[[0,1,32]],axis='columns')
normalized_df=(normalized_df-normalized_df.min())/(normalized_df.max()-normalized_df.min())
knn_dataset = {}
knn_labels = {}
for i in df.index:
    knn_dataset.update({df.loc[i,"id"]:normalized_df.loc[i].values.tolist()})
    knn_labels.update({df.loc[i,"id"]:df.loc[i,"diagnosis"]})

#Calculate euclidean distance between points
def distance(point1, point2):
    squared_difference = 0
    for i in range(len(point1)):
        squared_difference += (point1[i] - point2[i]) ** 2
    final_distance = squared_difference ** 0.5
    return final_distance

#Classify unknown point by k nearest neighbours in dataset
def classify(unknown, dataset, labels, k):
    distances = []
    #Looping through all points in the dataset
    for title in dataset:
        data = dataset[title]
        distance_to_point = distance(data, unknown)
        #Adding the distance and point associated with that distance
        distances.append([distance_to_point, title])
    distances.sort()
    #Taking only the k closest points
    neighbors = distances[0:k]
    num_M = 0
    num_B = 0
    for neighbor in neighbors:
        title = neighbor[1]
        if labels[title] == "M":
            num_M += 1
        elif labels[title] == "B":
            num_B += 1
    if num_M > num_B:
        return "M"
    else:
        return "B"

#Check model created from training set against known validation set points
def find_validation_accuracy(training_set, training_labels, validation_set, validation_labels, k):
    num_correct = 0
    for point in validation_set:
        guess = classify(validation_set[point],training_set,training_labels,k)
        if guess == validation_labels[point]:
            num_correct += 1
    return num_correct/len(validation_set)

#Split incoming data into a training set and validation set
training_set = {}
training_labels = {}
validation_set = {}
validation_labels = {}
for key,value in knn_dataset.items():
    if random.randrange(0, 10)>6:
        validation_set.update({key:value})
        validation_labels.update({key:knn_labels[key]})
    else:
        training_set.update({key:value})
        training_labels.update({key:knn_labels[key]})

# print("KNN Model accuracy:")
# print(find_validation_accuracy(training_set,training_labels,validation_set,validation_labels,5))

accuracies = []
for k in range(1,41):
    accuracies.append(find_validation_accuracy(training_set, training_labels, validation_set, validation_labels, k))

k_list = range(1,41)
plt.plot(k_list,accuracies)
plt.xlabel("k")
plt.ylabel("Validation Accuracy")
plt.title("KNN Model Accuracy")
plt.show()