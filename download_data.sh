#!/bin/bash
# Downloads the NSL-KDD train/test files into data/.
# Source: https://github.com/jmnwong/NSL-KDD-Dataset
set -e
mkdir -p data
curl -sL -o "data/KDDTrain+.txt" "https://raw.githubusercontent.com/jmnwong/NSL-KDD-Dataset/master/KDDTrain%2B.txt"
curl -sL -o "data/KDDTest+.txt" "https://raw.githubusercontent.com/jmnwong/NSL-KDD-Dataset/master/KDDTest%2B.txt"
echo "Downloaded NSL-KDD train/test sets to data/"
