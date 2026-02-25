import cv2
import os
folder="/Users/pulkitsingh/Documents/B.Tech/AIML/dataset/images/cat"
image=[]
for filename in os.listdir(folder):
    img = cv2.imread(os.path.join(folder,filename))
    if img is not None:
        image.append(img)

print("Total images loaded:",len(image))