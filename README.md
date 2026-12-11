# orbitYieldEstimation
Observatory class and orbit calculation for use in exoplanet yield estimation. To be used with EXOSIMS (https://github.com/dsavransky/EXOSIMS). 

## Contents
- MATLAB Ephemeris Conversion: MATLAB script that takes an ephemeris as an input and converts it to an orbit file readable by EXOSIMS. Note that EXOSIMS requires a heliocentric, J2000 ephemeris with units of AU/day, so if frame or unit conversion is required it is easiest to do within this script rather than within EXOSIMS.
- Orbit Files: Generated output from MATLAB Ephemeris Conversion (JD_TDB and State).
- Observatory Class: Class for interpolation of compatible .mat orbit file.

## Implementation
- Start with an ephemeris. If it is already heliocentric, J2000, AU/day then it goes through the simple MATLAB Ephemeris Conversion (e.g. convHorizDataTESS.m, convHorizDataKepler.m). Make sure to keep track of the name of the .mat file you choose to generate ("EXOSIMS-ready file" in line 4).
- In the corresponding Observatory class for the orbit, ensure the path to the .mat file is in line 29. For convenience, you can move the .mat file to the EXOSIMS/Observatory folder.
- You must put the Observatory class for the orbit into the EXOSIMS/Observatory folder before running the simulation.
- In your EXOSIMS simulation setup, assign the name of your new Observatory file as the "Observatory" module in your specifications.

## Troubleshooting
- Specifying "missionStart" within the simulation specifications might be necessary for your provided ephemeris. Check the start of your ephemeris.
- Specifying "cachedir" within the simulation specification also might be necessary. Ensure that the simulation is not reusing variables from a different orbit or configuation before each run.
