# Insurance System (TMA4093 Group 9)

This repo is for our TMA4093 Software Maintenance and Configuration Management project.

We are using the Insurance Company Management System from our TMF2243 OOSE project. It is a simple console program written in Python 3. We use it to try out four maintenance changes (CR-01 to CR-04) using Git and GitHub.

Original authors: Asha binti Aziz (97281), Cyndelyn Devung Elisa (97337), Mishellyiana Su (97519) and Nur Ainainihanan binti Rozman (97650).

## How to run

Make sure Python 3 is installed, then run:

    python 97281_97337_97519_97650.py

## Versions

- v1.0-baseline: original code before any changes
- v1.1: version after CR-01 to CR-04 (for demonstration only)

## Folders

- `97281_97337_97519_97650.py`: main program
- `.github/`: issue template and pull request template
- `docs/original/`: original OOSE Assignment 1 and 2 reports
- `docs/scm/`: status log, audit and evidence (added later)

## How we make changes

1. Raise an issue using the Change Request template
2. Wait for the issue to get the `approved` label
3. Create a branch, e.g. `change/CR-01-short-description`
4. Commit with the CR ID, e.g. `fix(CR-01): change prompt text (#1)`
5. Open a pull request with `Closes #1` and get one review
6. Merge into main
