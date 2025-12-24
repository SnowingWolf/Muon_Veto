# Muon Veto Paper - AI Coding Instructions

## Project Overview
This workspace contains the LaTeX source code for the "Muon Veto" physics paper (Westlake University). The project uses a modular structure with a central preamble and Python helper scripts for maintenance.

## Architecture & Structure
- **Main Document**: `muon_veto.tex` is the root file. It inputs `preamble.tex`.
- **Configuration**: `preamble.tex` contains all package imports, custom macros, and style definitions.
- **Bibliography**: Managed via `biblatex` with `biber` backend. Source file is `references.bib`.
- **Build System**: Uses `latexmk` configured in `latexmkrc`.
- **Helper Scripts**:
  - `clean_latex.py`: Removes auxiliary files (aux, bbl, etc.) to ensure clean builds.
  - `extract_bib.py`: Tool to extract cited references from a master bibliography.

## Build & Workflow
- **Compilation**: The project is configured for `pdflatex` with `-shell-escape` enabled (required for TikZ externalization).
  - Command: `latexmk -pdf -shell-escape -interaction=nonstopmode -synctex=1 muon_veto.tex`
- **Cleaning**: Run `python clean_latex.py` to clean build artifacts.

## Coding Conventions

### LaTeX Patterns
- **Graphics**: ALWAYS use the custom `\maybeinclude[options]{path}` command instead of `\includegraphics`. This handles missing files gracefully by drawing a placeholder.
  - Example: `\maybeinclude[width=0.5\textwidth]{image/my_plot.png}`
- **Cross-Referencing**: Use the defined shorthand macros for consistency:
  - Figures: `\Fig{label}` (e.g., `\Fig{fig:setup}`)
  - Tables: `\Tab{label}`
  - Equations: `\Eq{label}`
  - Sections: `\Sec{label}`
  - References: `\Ref{key}` or `\Refs{key}`
- **Math & Physics**:
  - Use `physics` package macros (e.g., `\abs{}`, `\norm{}`).
  - Use `\mathrm{}` for units if `siunitx` is not explicitly used (e.g., `~20~\mathrm{cm}`).
- **TikZ**: TikZ libraries are loaded in `preamble.tex`. Externalization is configured but may be commented out; check `preamble.tex` before enabling.

### Python Scripts
- When modifying `clean_latex.py`, ensure the list of extensions covers all `latexmk` and `biber` generated files.
- `extract_bib.py` parses `\cite{...}` commands; ensure regex patterns account for `\Ref` and `\Refs` if modifying.

## Key Files
- `muon_veto.tex`: Main content.
- `preamble.tex`: Style and package definitions.
- `latexmkrc`: Build configuration.
