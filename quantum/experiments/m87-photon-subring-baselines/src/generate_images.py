"""Generate direct and subring images with AART's equatorial Kerr model."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import h5py
import numpy as np
from aart import lensingbands, parameters, radialintensity, raytracing


def generate(output, refinement):
    """Use the same geodesics for two emissivity models at an M87-like inclination."""
    with TemporaryDirectory(prefix="m87-aart-") as work:
        spacings = [round(step / refinement, 5) for step in (0.16, 0.08, 0.10)]
        pars = parameters.generate_dict(
            [0.94], [17], [1.0], limits=18,
            dx0=spacings[0], dx1=spacings[1], dx2=spacings[2],
            mup=[1 - np.sqrt(1 - 0.94**2)], npointsS=160, path=work + "/",
        )
        lensingbands.clb(**pars)
        raytracing.raytrace(**pars)
        root = Path(work)
        image = {"spacing_M": spacings, "spin": 0.94, "inclination_deg": 17}
        with h5py.File(next(root.glob("LensingBands*.h5")), "r") as bands:
            for order in (0, 1):
                image[f"grid_{order}"] = bands[f"grid{order}"][:]
        for model, gamma in enumerate((-1.5, -2.0)):
            pars["gammap"] = [gamma]
            radialintensity.cintensity(**pars)
            product = next(root.glob(f"Intensity*_gp_{gamma}_*.h5"))
            with h5py.File(product, "r") as source:
                for order in (0, 1):
                    pixels = source[f"bghts{order}"][:].ravel()
                    assert pixels.size == len(image[f"grid_{order}"])
                    assert np.isfinite(pixels).all() and pixels.min() >= 0
                    assert pixels.max() > 0
                    image[f"light_{model}_{order}"] = pixels
        np.savez_compressed(output, **image)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--refinement", type=float, default=1.0)
    args = parser.parse_args()
    generate(args.output, args.refinement)
