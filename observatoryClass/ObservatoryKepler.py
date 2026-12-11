import os
import numpy as np
import astropy.units as u
from scipy.io import loadmat
from scipy.interpolate import interp1d
from EXOSIMS.Prototypes.Observatory import Observatory


class ObservatoryKepNew(Observatory):
    """
    Kepler Observatory class using a heliocentric J2000 ecliptic trajectory obtained from JPL Horizons
    Earth-trailing orbit modeled after Kepler spacecraft orbit
    Position: AU
    Velocity: AU/day
    Time: JD TDB
    """

    def __init__(self, orbit_datapath=None, **specs):

        Observatory.__init__(self, **specs)

        #if orbit_datapath is None:
        #    raise ValueError("orbit_datapath must be specified.")

        #if not os.path.isfile(orbit_datapath):
        #    raise FileNotFoundError(orbit_datapath)

        # Load Horizons trajectory
        data = loadmat("/Users/Yael/Desktop/newEphem/KepOrbitNew.mat")  # Specify path to .mat file

        self.jd_tdb = data["jd_tdb"].flatten()
        self.state = data["state"]

        # Position in heliocentric ecliptic coordinates
        self.r = self.state[:, 0:3]

        # Velocity in heliocentric ecliptic coordinates
        self.v = self.state[:, 3:6]
        
        # Interpolate position
        self.r_interp = interp1d(
            self.jd_tdb,
            self.r,
            axis=0,
            kind="linear",
            bounds_error=True
        )

        # Interpolate velocity
        self.v_interp = interp1d(
            self.jd_tdb,
            self.v,
            axis=0,
            kind="linear",
            bounds_error=True
        )

        self._outspec["orbit_datapath"] = orbit_datapath

    def orbit(self, currentTime, eclip=False):
        """
        Return heliocentric observatory position.

        Parameters
        ----------
        currentTime : astropy.time.Time
            Absolute mission time.
        eclip : bool
            If True, return ecliptic coordinates.
            Otherwise return equatorial coordinates.

        Returns
        -------
        astropy.units.Quantity
            Observatory position in AU, shape (N,3).
        """

        # Convert mission time to Julian Date TDB
        t = np.atleast_1d(currentTime.tdb.jd)

        # Interpolate heliocentric ecliptic position
        r_obs = self.r_interp(t) * u.AU

        # Convert to equatorial coordinates
        if not eclip:
            r_obs = self.eclip2equat(r_obs, currentTime)

        return r_obs