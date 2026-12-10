import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import Sequential, models, layers, datasets
from tensorflow.keras.layers import Dense, Flatten
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

class_name = [
    "Naruto", "Sasuke"
]
dataPath = Path(__file__).resolve().parent/"Training_Data"
(x_train, y_train), (x_test, y_test) = dataPath
#confirming the data: lable pair
print(y_test[0]) # give me the lable for the first item ion the testing list

plt.imshow(x_test[0]) # show me yhr image for the first item in the testing list
plt.show() # put the image out
