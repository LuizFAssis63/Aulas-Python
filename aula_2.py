import tensorflow as tf
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X = iris.data   
y = iris.target

colunas = iris.feature_names
df = pd.DataFrame(X, columns=colunas)
df['target'] = y

df['target_name'] = [iris.target_names[i] for i in y]

print(" TensorFlow carregado.", tf.__version__)
print("\nConjunto de dados Iris:")

print("Formas dos arrays:", "X:", X.shape, "y:", y.shape)
print("\nPrimeiras 5 linhas do DataFrame:\n", df.head())
print("Nomes das colunas:", colunas)
print("Nomes das classes:", list(iris.target_names))

print(df.head())