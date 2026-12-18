import tensorflow as tf
from keras.src.metrics import accuracy_metrics
from tensorflow import keras
from tensorflow.keras import Sequential, models, layers, datasets
from tensorflow.keras.layers import Dense, Flatten
import matplotlib.pyplot as plt
from pathlib import Path
import os
import numpy as np


# Point directly to the file, not the folder
dataPath = "/Users/awickline872/Documents/GitHub/AI_Final_Exam_Project_TiCS_AW/Training_Data"

trainPath = "/Users/awickline872/Documents/GitHub/AI_Final_Exam_Project_TiCS_AW/Training_Data/train"
testPath = "/Users/awickline872/Documents/GitHub/AI_Final_Exam_Project_TiCS_AW/Training_Data/test"


train_data = tf.keras.utils.image_dataset_from_directory(
    trainPath,
    image_size=(128,128),
    batch_size=32
)
test_data = tf.keras.utils.image_dataset_from_directory(
    testPath,
    image_size=(128, 128),
    batch_size=32
)
print("Classes:", train_data.class_names)



x_train = np.concatenate([x.numpy() for x, y in train_data])
y_train = np.concatenate([y.numpy() for x, y in train_data])
# the np.concatenate function combines arrays together
# the X.numpy tells in to only get the x and the for loop goes through the test data an gets the stuff

# Extract testing images and labels
x_test = np.concatenate([x.numpy() for x, y in test_data])
y_test = np.concatenate([y.numpy() for x, y in test_data])


print(y_test[0])
plt.imshow(x_test[0])
plt.show()
x_train = x_train.astype('float32')/225.0
x_test = x_test.astype('float32')/225.0
y_train = y_train.flatten()
y_test = y_test.flatten()
print(y_test[0])
plt.imshow(x_test[0])
plt.show()
list = []

model = Sequential()


model.add(layers.Conv2D(64,(5,5), activation='relu', padding='same'))
model.add(layers.BatchNormalization())
model.add(layers.Activation('relu'))
model.add(layers.Dropout(0.50))


model.add(layers.Conv2D(32, (3,3), padding='same'))
model.add(layers.Activation('relu'))
model.add(layers.Dropout(0.35))

model.add(layers.Flatten())


model.add(layers.Dense(128))
model.add(layers.BatchNormalization())
model.add(layers.Activation('relu'))
model.add(layers.Dropout(0.25))
model.add(layers.Dense(10, activation='softmax'))


model.summary()





model.compile(loss="sparse_categorical_crossentropy",
               optimizer='Adam',
               metrics=[
                   "accuracy"

                        ])

print(model.compute_mask)
#RUN
history = model.fit(x_train, y_train,epochs=10)

accuracies = history.history["accuracy"]
plt.plot(accuracies)
plt.show()