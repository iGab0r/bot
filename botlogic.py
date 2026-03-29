import random
from keras.models import load_model  # TensorFlow is required for Keras to work
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np



def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>123456789qwertyuiopasdfghjlzxcvnmQWERTYUIOPASDFGHJKLZXCVBNM"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def gen_emodji():
    emodji = ["\U0001f600", "\U0001f642", "\U0001F606", "\U0001F923","\U0001F911","\U0001F60E","\U0001F631","\U0001F4B2","\U0001F48E"]
    return random.choice(emodji)

def flip_coin():
    flip = random.randint(0, 2)
    if flip == 0:
        return "ОРЕЛ"
    else:
        return "РЕШКА"
    

def get_class(model_path, labels_path, image_path):
    # Disable scientific notation for clarity
    np.set_printoptions(suppress=True)

    # Load the model
    model = load_model(model_path, compile=False)

    # Load the labels
    class_names = open(labels_path, "r").readlines()

    # Create the array of the right shape to feed into the keras model
    # The 'length' or number of images you can put into the array is
    # determined by the first position in the shape tuple, in this case 1
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # Replace this with the path to your image
    image = Image.open(image_path).convert("RGB")

    # resizing the image to be at least 224x224 and then cropping from the center
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # turn the image into a numpy array
    image_array = np.asarray(image)

    # Normalize the image
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    # Load the image into the array
    data[0] = normalized_image_array

    # Predicts the model
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]

    # Print prediction and confidence score
    if class_name[0] == '0':
        return 'преобладет синий цвет'
    elif class_name[0] == "1":
        return 'преобладает красный цвет'
    elif class_name[0] == "2":
        return 'преобладает жёлтый цвет'
    elif class_name[0] == "3":
        return 'преобладает зеленый цвет'
    elif class_name[0] == "4":
        return 'преобладает чёрный цвет'
    else:
        return "цвета нет в базе данных"

