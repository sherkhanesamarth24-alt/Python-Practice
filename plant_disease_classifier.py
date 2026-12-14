
import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator


# Dataset configuration
DATASET_PATH = "PlantVillage"

IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 10


# Load and preprocess images
datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.2,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True
)


train_data = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    seed=42
)


validation_data = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    seed=42
)


# Build CNN model
model = models.Sequential([

    layers.Input(shape=(128, 128, 3)),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D(2, 2),

    layers.Flatten(),

    layers.Dense(256, activation="relu"),

    layers.Dropout(0.4),

    layers.Dense(
        train_data.num_classes,
        activation="softmax"
    )

])


# Compile model
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)


# Train model
history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS
)


# Evaluate model
loss, accuracy = model.evaluate(validation_data)

print("\nValidation Accuracy:", accuracy * 100, "%")


# Save model
model.save("plant_disease_model.keras")


# Plot training accuracy
plt.plot(history.history["accuracy"], label="Training")

plt.plot(
    history.history["val_accuracy"],
    label="Validation"
)

plt.title("Plant Disease Classification Accuracy")

plt.xlabel("Epochs")
plt.ylabel("Accuracy")

plt.legend()
plt.show()


print("\nModel saved successfully!")

