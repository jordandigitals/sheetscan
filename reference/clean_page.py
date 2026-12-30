"""Turn a photo of a printed page into a sharp black and white page.

Usage: python clean_page.py photo.jpg page.tif
Needs: opencv-python, numpy, Pillow

The paper is evened out first, then each spot is compared with the area around
it. One cut-off for the whole page would lose pale print.
"""
import sys

import cv2
import numpy as np
from PIL import Image


def even_paper(grey):
    """Divide the page by an estimate of its paper, so shadows and yellowing become white."""
    k = int(25 * max(grey.shape) / 1000) | 1
    small = cv2.resize(grey, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
    spread = cv2.dilate(small, np.ones((7, 7), np.uint8))
    paper = cv2.medianBlur(spread, max(3, min(k // 4 * 2 + 1, 31)))
    paper = cv2.GaussianBlur(paper, (0, 0), 4)
    paper = cv2.resize(paper, (grey.shape[1], grey.shape[0]))
    return np.clip(grey.astype(np.float32) / np.maximum(paper, 60) * 255, 0, 255).astype(np.uint8)


def ink(grey, target_height=2500):
    """Return a page of 0 (ink) and 255 (paper), judged against the area around each spot."""
    page = even_paper(grey)
    scale = max(1.0, target_height / page.shape[0])
    if scale > 1:
        page = cv2.resize(page, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    page = cv2.GaussianBlur(page, (0, 0), 0.7)
    box = int(page.shape[0] / 45) | 1
    mean = cv2.boxFilter(page, cv2.CV_32F, (box, box))
    square = cv2.boxFilter(page.astype(np.float32) ** 2, cv2.CV_32F, (box, box))
    spread = np.sqrt(np.maximum(square - mean * mean, 0))
    limit = np.clip(mean * (1 + 0.22 * (spread / 110 - 1)), 125, 222)
    return (page >= limit).astype(np.uint8) * 255


def main():
    grey = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    if grey is None:
        sys.exit("Could not read the photo.")
    Image.fromarray(ink(grey)).convert("1", dither=0).save(sys.argv[2], compression="group4")


if __name__ == "__main__":
    main()
