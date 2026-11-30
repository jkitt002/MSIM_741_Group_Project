NHANES VTK Explorer - corrected modular starter

Replace your corresponding files in src/ with the files in this package.
Keep the three NHANES XPT files in the project's data/ directory:
DEMO_L.XPT, BMX_L.XPT, BPXO_L.XPT

Run from the project root:
    python main.py

Keyboard controls:
    X / Y / Z : cycle the variable on that axis
    C          : cycle the color variable
    F          : toggle age filter (starts at age <= 40)
    [ / ]      : lower / raise age limit by 5 while filter is enabled
    R          : reset plot and filter

Point picking displays selected participant values and highlights the picked point.

Note: this is an exploratory visualization of NHANES participants. It does not apply
NHANES survey weights and should not be interpreted as a weighted national estimate.
