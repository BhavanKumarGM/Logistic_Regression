# Logistic Regression

## Overview

This project implements **Logistic Regression** for binary classification.

It predicts whether an input belongs to class `0` or `1`.

Examples:
- Spam / Not Spam  
- Pass / Fail  
- Yes / No  

---

## How It Works

1. Input features (X) are taken.
2. Features are multiplied by weights (w).
3. A bias (b) is added.
4. The result is passed through the **sigmoid function**.
5. The output is a probability between 0 and 1.

If probability ≥ 0.5 → Class 1  
If probability < 0.5 → Class 0  

---

## Mathematical Formula

Linear equation:

z = wX + b


Sigmoid function:

σ(z) = 1 / (1 + e^-z)


Loss function used:

Binary Cross Entropy

---

## Features

- Sigmoid implementation
- Binary cross-entropy loss
- Gradient descent optimization
- Weight and bias updates
- Prediction function

---

## How to Run

Clone the repository:

git clone https://github.com/your-username/Logistic_Regression.git
cd Logistic_Regression


Run the training script:

python train.py


You should see the loss decreasing during training.

---

## Purpose

This project helps in understanding:

- How logistic regression works internally
- How gradients are calculated
- How optimization improves the model

---

## License

MIT License
