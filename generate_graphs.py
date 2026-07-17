import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(r"C:\Users\HP\Downloads\airplane.v1i.yolov11 (1)\runs\detect\train\results.csv")

plt.figure(figsize=(10,5))

plt.plot(data["epoch"], data["metrics/mAP50(B)"], label="mAP50")
plt.plot(data["epoch"], data["metrics/precision(B)"], label="Precision")
plt.plot(data["epoch"], data["metrics/recall(B)"], label="Recall")

plt.xlabel("Epoch")
plt.ylabel("Score")
plt.title("YOLOv11 Training Performance")
plt.legend()
plt.grid()

plt.savefig("training_performance.png")

plt.show()