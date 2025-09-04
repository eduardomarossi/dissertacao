import importlib
import os

from sklearn.neural_network import MLPClassifier
from mcm.dataset import mnist_784_fetch_all, mnist_784_fetch_only_zeros_ones
from mcm.weights import write_weights_hidden_layer
import argparse

if __name__ == '__main__':
  parser = argparse.ArgumentParser()
  parser.add_argument('model_folder', type=str)
  args = parser.parse_args()

  config = importlib.import_module(f"{args.model_folder}.config")

  if config.MLP_OUTPUT_LAYER > 1:
    X_train, X_test, y_train, y_test = mnist_784_fetch_all(reduce_values_by=config.REDUCE_X_VALUES_BY)
  else:
    X_train, X_test, y_train, y_test = mnist_784_fetch_only_zeros_ones(reduce_values_by=config.REDUCE_X_VALUES_BY)
  print('Training data and target sizes: \n{}, {}'.format(X_train.shape,y_train.shape))
  print('Test data and target sizes: \n{}, {}'.format(X_test.shape,y_test.shape))

  clf: MLPClassifier = MLPClassifier(random_state=1, max_iter=1000, solver='sgd', activation='logistic', hidden_layer_sizes=config.MLP_LAYER_SETUP, tol=1e-4, verbose=True).fit(X_train, y_train)
  print(f'MLP classifier, solver sgd, activation logistic (sigmoid), hidden layer size {config.MLP_LAYER_SETUP}, max iter 1000')
  print(clf.out_activation_)
  y_pred = clf.predict(X_test)
  acertos = 0
  for i in range(len(y_test)):
    if int(y_pred[i]) == int(y_test[i]):
      acertos += 1

  print('Accuracy: {}'.format(acertos/len(y_test)))

  print('Coeficientes')
  print('W1=')
  W1 = clf.coefs_[0]
  print(W1)
  print('W2=')
  W2 = clf.coefs_[1]
  print(W2)
  W3 = None
  W4 = None
  b3 = None
  b4 = None
  if len(config.MLP_LAYER_SETUP) >= 2:
    print('W3=')
    W3 = clf.coefs_[2]
    print(W3)
  if len(config.MLP_LAYER_SETUP) >= 3:
    print('W4=')
    W4 = clf.coefs_[3]
    print(W4)
  
  print('b1=')
  b1 = clf.intercepts_[0]
  print(b1)
  print('b2=')
  b2 = clf.intercepts_[1]
  print(b2)
  if len(config.MLP_LAYER_SETUP) >= 2:
    print('b3=')
    b3 = clf.intercepts_[2]
    print(b3)
  if len(config.MLP_LAYER_SETUP) >= 3:
    print('b4=')
    b4 = clf.intercepts_[3]
    print(b4)
  write_weights_hidden_layer(os.path.join(args.model_folder, 'weights.csv'), W1, W2, b1, b2, W3, b3, W4, b4)
  f=open(os.path.join(args.model_folder, 'stats.csv'), 'w')
  f.write('Accuracy\n')
  f.write(str(acertos/len(y_test)))
  f.close()