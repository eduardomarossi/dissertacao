import csv
import numpy as np


def get_weights_count(path, layers=1):
    weights = 0
    if layers > 3:
        raise ValueError("This function supports up to 3 hidden layers.")
    with open(path, newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=';', quotechar='"')
        row = reader.__next__()
        weights += int(row[2]) * int(row[3])
        for i in range(int(row[2])):
            row = reader.__next__()
        row = reader.__next__()
        weights += int(row[2]) * int(row[3])
        for i in range(int(row[2])):
            row = reader.__next__()
        if layers > 1:
            row = reader.__next__()
            weights += int(row[2]) * int(row[3])
            for i in range(int(row[2])):
                row = reader.__next__()
        if layers > 2:
            row = reader.__next__()
            weights += int(row[2]) * int(row[3])
            for i in range(int(row[2])):
                row = reader.__next__()
        row = reader.__next__()
        weights += int(row[2]) * int(row[3])
        for i in range(int(row[2])):
            row = reader.__next__()
        row = reader.__next__()
        weights += int(row[2]) * int(row[3])
        for i in range(int(row[2])):
            row = reader.__next__()
        if layers > 1:
            row = reader.__next__()
            weights += int(row[2]) * int(row[3])
            for i in range(int(row[2])):
                row = reader.__next__()
        if layers > 2:
            row = reader.__next__()
            weights += int(row[2]) * int(row[3])
            for i in range(int(row[2])):
                row = reader.__next__()
    return weights

def load_weights_hidden_layer(path, layers=1):
    if layers > 3:
        raise ValueError("This function supports up to 3 hidden layers.")
    with open(path, newline='') as csvfile:
        reader = csv.reader(csvfile, delimiter=';', quotechar='"')
        row = reader.__next__()
        W1 = np.zeros((int(row[2]), int(row[3])))
        for i in range(W1.shape[0]):
            row = reader.__next__()
            for j in range(W1.shape[1]):
                W1[i][j] = float(row[j])
        row = reader.__next__()
        W2 = np.zeros((int(row[2]), int(row[3])))
        for i in range(W2.shape[0]):
            row = reader.__next__()
            for j in range(W2.shape[1]):
                W2[i][j] = float(row[j])
        if layers > 1:
            row = reader.__next__()
            W3 = np.zeros((int(row[2]), int(row[3])))
            for i in range(W3.shape[0]):
                row = reader.__next__()
                for j in range(W3.shape[1]):
                    W3[i][j] = float(row[j])
        else:
            W3 = None
        if layers > 2:
            row = reader.__next__()
            W4 = np.zeros((int(row[2]), int(row[3])))
            for i in range(W4.shape[0]):
                row = reader.__next__()
                for j in range(W4.shape[1]):
                    W4[i][j] = float(row[j])
        else:
            W4 = None
        row = reader.__next__()
        b1 = np.zeros((int(row[2]), int(row[3])))
        for i in range(b1.shape[0]):
            row = reader.__next__()
            for j in range(b1.shape[1]):
                b1[i][j] = float(row[j])
        row = reader.__next__()
        b2 = np.zeros((int(row[2]), int(row[3])))
        for i in range(b2.shape[0]):
            row = reader.__next__()
            for j in range(b2.shape[1]):
                b2[i][j] = float(row[j])
        if layers > 1:
            row = reader.__next__()
            b3 = np.zeros((int(row[2]), int(row[3])))
            for i in range(b3.shape[0]):
                row = reader.__next__()
                for j in range(b3.shape[1]):
                    b3[i][j] = float(row[j])
        else:
            b3 = None
        if layers > 2:
            row = reader.__next__()
            b4 = np.zeros((int(row[2]), int(row[3])))
            for i in range(b4.shape[0]):
                row = reader.__next__()
                for j in range(b4.shape[1]):
                    b4[i][j] = float(row[j])
        else:
            b4 = None
    return W1, W2, b1, b2, W3, b3, W4, b4


def write_weights_hidden_layer(file_path, W1, W2, b1, b2, W3=None, b3=None, W4=None, b4=None):
    with open(file_path, 'w', newline='') as csvfile:
        w = csv.writer(csvfile, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        w.writerow(['W1', 'Dimensions', len(W1), len(W1[0])])
        for i in range(len(W1)):
            w.writerow(W1[i])
        w.writerow(['W2', 'Dimensions', len(W2), len(W2[0])])
        for i in range(len(W2)):
            w.writerow(W2[i])
        if W3 is not None:
            w.writerow(['W3', 'Dimensions', len(W3), len(W3[0])])
            for i in range(len(W3)):
                w.writerow(W3[i])
        if W4 is not None:
            w.writerow(['W4', 'Dimensions', len(W4), len(W4[0])])
            for i in range(len(W4)):
                w.writerow(W4[i])
        w.writerow(['b1', 'Dimensions', 1, len(b1)])
        w.writerow(b1)
        w.writerow(['b2', 'Dimensions', 1, len(b2)])
        w.writerow(b2)
        if b3 is not None:
            w.writerow(['b3', 'Dimensions', 1, len(b3)])
            w.writerow(b3)
        if b4 is not None:
            w.writerow(['b4', 'Dimensions', 1, len(b4)])
            w.writerow(b4)
    print('Weights written to weights.csv')
