import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("students.csv")
print(df)
plt.bar(df["Name"], df["Marks"])
plt.axhline(y=50, color="red")
plt.title("Students Marks")
plt.ylabel("Marks")
plt.xlabel("Names")
plt.tight_layout()
plt.show()
# Prediction: Anmol touches the line, 2 bars below (Rahul, Reeta)