import os
import sys
import time
import shutil
import random
import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow.keras.models import Sequential, Model
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout, BatchNormalization
from tensorflow.keras.layers import GlobalAveragePooling2D
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.initializers import HeUniform
from tensorflow.keras.callbacks import ModelCheckpoint

from sklearn.metrics import accuracy_score

gpu_list = tf.config.list_physical_devices('GPU')

device = "gpu" if gpu_list !=[] else "cpu"
print(f"Device available for training: {device}")

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0' # Disable oneDNN optimizations to avoid potential issues with certain operations
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3' # Suppress TensorFlow logging (1 = INFO, 2 = WARNING, 3 = ERROR)

# Set seed for reproducibility
seed_value = 7331
random.seed(seed_value)
np.random.seed(seed_value)
tf.random.set_seed(seed_value)

## You can use this cell to type the code to complete the task.


"""tar_file = "images_dataSAT.tar"   # file is in parent/current directory
extract_path = "."                # same directory

if not os.path.exists(tar_file):
    raise FileNotFoundError("Dataset tar file not found")

with tarfile.open(tar_file, "r") as tar:
    tar.extractall(path=extract_path)

print("Dataset extracted successfully")"""

extract_dir = "."  # Assuming the tar file is extracted in the current directory
dataset_path = os.path.join(extract_dir, "images_dataSAT")

fnames = []
for dirname, _, filenames in os.walk(dataset_path):
    for filename in filenames:
        fnames.append(os.path.join(dirname, filename))

img_w, img_h = 64, 64
n_channels = 3
batch_size = 128
lr = 0.001 # Learning rate
n_epochs = 3 # set to low number for your convenience. You can change this to any number of your liking

steps_per_epoch = None
validation_steps = None 

model_name = "ai_capstone_keras_best_model.model.keras"

datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40, 
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode="nearest",
    validation_split=0.2
                            )

train_generator = datagen.flow_from_directory(
    dataset_path,
    target_size = (img_w, img_h),
     batch_size= batch_size,
    class_mode="binary",
    subset="training"
 )

## You can use this cell to type the code to complete the task.
validation_generator = datagen.flow_from_directory(
    dataset_path,
    target_size =(img_w, img_h),
    batch_size = batch_size, 
    class_mode="binary",
    subset="validation"
)

loss = "binary_crossentropy"
model.compile(optimizer=Adam(learning_rate=lr),
              loss=loss, 
              metrics=["accuracy"])

print(model.summary())


"""tar_file = "images_dataSAT.tar"   # file is in parent/current directory
extract_path = "."                # same directory

if not os.path.exists(tar_file):
    raise FileNotFoundError("Dataset tar file not found")

with tarfile.open(tar_file, "r") as tar:
    tar.extractall(path=extract_path)

print("Dataset extracted successfully")"""


