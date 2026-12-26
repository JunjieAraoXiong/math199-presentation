# Editing the illustrations

[Return to the visual guide](../README.md)

The figures use TikZ for geometry, diagrams, annotations and exact constructions. PGFPlots computes the power curves in 01B. Each numbered TeX file contains two figures, with shared typography, colors and mathematical notation defined in [style.tex](style.tex).

## Build

Use Python 3.9 or later, a TeX installation with the standalone, newtx, sourcesanspro, TikZ and PGFPlots packages, and Poppler’s pdftocairo. Put pdflatex and pdftocairo on the command path. Run these commands from this folder.

~~~sh
python3 build.py 4
python3 build.py
~~~

The first command regenerates just the two probability figures. The second rebuilds all twenty SVGs in the topic folders. The build compiles the TeX in a temporary directory and converts each page into a scalable graphic. Figure labels are paths so readers can view the notation without installing fonts.

## Design choices

- **Preserve position when the question changes.** In 04A the bag outcomes stay fixed while the highlighted denominator changes. In 09A and 09B every starting position stays in place.
- **Show the exception.** The first five points in 00A include the boundary case. The contrast between the fifth and sixth points is the difference between equality and a strict bound.
- **Separate geometry from the data.** In 08B the radius of the circle stays fixed. Stroke length encodes magnitude, signs identify polarity and rotation explains cancellation.
- **State the claim in the caption.** The surrounding Markdown contains the derivation, plus a text alternative for every figure.

For changes to an example, update its TeX file, the corresponding problem statement and the image description together. The source files are numbered 00 through 09 in course order.
