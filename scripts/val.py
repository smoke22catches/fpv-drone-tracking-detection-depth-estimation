from ultralytics import YOLO
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--dataset")
    parser.add_argument("-w", "--weights")
    args = parser.parse_args()

    dataset = args.dataset
    weights = args.weights

    model = YOLO(weights)
    metrics = model.val(data=dataset)

    print(metrics.box)

if __name__ == '__main__':
    main()