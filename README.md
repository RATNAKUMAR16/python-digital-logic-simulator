# Python Digital Logic Simulator

Evaluate Boolean gates and generate truth tables with explicit binary input validation.

## Objective
Practice Boolean functions and truth-table construction.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+; no dependencies.

## Working Principle
Inputs are exactly integer 0 or 1. AND, OR, NOT, NAND, NOR, XOR, and XNOR use Boolean truth tables; this is not an electrical model.

## Implementation
Gate functions are in `src/logic.py`; the command-line demo prints a two-input truth table.

## Execution Instructions
`python src/logic.py`; run `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: logical software simulation only.

## Results and Output
Truth-table rows are computed from the listed functions; no circuit hardware is simulated.

## Applications
Introductory digital logic and verification exercises.

## Future Improvements
Add multi-bit buses, expression evaluation, and sequential logic models.
