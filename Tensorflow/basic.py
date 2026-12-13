import tensorflow as tf

# 1. Constants (Immutable data)
x = tf.constant([[1.0, 2.0], [3.0, 4.0]])

# 2. Variables (Mutable data - used for weights/biases that change during training)
w = tf.Variable([[0.5], [1.0]])

# 3. Matrix Multiplication
y = tf.matmul(x, w)
print(y.numpy())  # Easily switch back to NumPy arrays