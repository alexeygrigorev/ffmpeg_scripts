#!/bin/bash


IN_FILE=$1
OUT_FILE=$2
START=$3
END=$4

DIR="$(dirname "$0")"
DURATION=$(python ${DIR}/delta.py $START $END)
echo $DURATION



ffmpeg -ss $START -i ${IN_FILE} -to $DURATION -c copy ${OUT_FILE}