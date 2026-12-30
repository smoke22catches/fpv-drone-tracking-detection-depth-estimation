from ultralytics import YOLO
import argparse

def main():
    parser = argparse.ArgumentParser(prog="Training script")
    parser.add_argument("-d", "--dataset")
    args = parser.parse_args()

    dataset = args.dataset

    model = YOLO('yolo11n.pt')
    model.train(
        data=dataset,
        single_cls=True,
        save=True
    )

if __name__ == '__main__':
    main()
