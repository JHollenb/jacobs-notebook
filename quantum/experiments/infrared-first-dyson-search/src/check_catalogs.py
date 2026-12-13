# /// script
# requires-python = ">=3.12"
# dependencies = ["astropy>=7,<9", "truststore>=0.10,<1"]
# ///
"""Reproduce the public catalog checks for WISE J125822.90+272519.4."""

import json
import math
import ssl
from datetime import datetime, timezone
from io import BytesIO
from urllib.parse import urlencode
from urllib.request import urlopen

import truststore
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.io.votable import parse


WISE_NAME = "J125822.90+272519.4"
RADIO_NAME = "ILTJ125822.95+272519.6"
WISE_URL = (
    "https://irsa.ipac.caltech.edu/SCS?"
    "table=allwise_p3as_psd&RA=194.59544&DEC=27.42208&SR=0.001"
)
LEGACY_BRICK = "1944p275"
LEGACY_URL = (
    "https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/"
    f"tractor/194/tractor-{LEGACY_BRICK}.fits"
)
CROSS_MATCH_RADIUS_ARCSEC = 8
WISE_AB_OFFSETS = {"w1": 2.699, "w2": 3.339, "w3": 5.174, "w4": 6.620}


def download(url):
    context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    with urlopen(url, context=context, timeout=45) as response:
        return BytesIO(response.read())


def read_catalog(url):
    document = parse(download(url))
    for resource in document.resources:
        for info in resource.infos:
            if info.name == "QUERY_STATUS" and info.value != "OK":
                raise RuntimeError(f"Catalog query failed: {info.value} {info.content}")
    return document.get_first_table().to_table(use_names_over_ids=True)


def vizier_cone(catalog, position, columns):
    params = {
        "-source": catalog,
        "-c": f"{position.ra.deg:.10f} {position.dec.deg:.10f}",
        "-c.rs": CROSS_MATCH_RADIUS_ARCSEC,
        "-out": columns,
        "-out.max": "100",
    }
    return "https://vizier.cfa.harvard.edu/viz-bin/votable?" + urlencode(params)


def position_dict(position):
    return {"ra_deg": position.ra.deg, "dec_deg": position.dec.deg}


def main():
    wise_table = read_catalog(WISE_URL)
    wise, = wise_table[wise_table["designation"] == WISE_NAME]
    wise_position = SkyCoord(wise["ra"], wise["dec"], unit="deg")

    # Convert the catalog's Vega magnitudes to nominal AB flux densities.
    wise_bands = {}
    for band, offset in WISE_AB_OFFSETS.items():
        vega_mag = round(float(wise[f"{band}mpro"]), 3)
        wise_bands[band] = {
            "vega_magnitude": vega_mag,
            "vega_magnitude_error": round(float(wise[f"{band}sigmpro"]), 3),
            "snr": round(float(wise[f"{band}snr"]), 1),
            "nominal_flux_density_mjy": 3631e3 * 10 ** (-0.4 * (vega_mag + offset)),
        }
    w1, w2, w3, w4 = (band["vega_magnitude"] for band in wise_bands.values())
    nominal_flux_ratio = (
        wise_bands["w4"]["nominal_flux_density_mjy"]
        / wise_bands["w1"]["nominal_flux_density_mjy"]
    )

    lotss_url = vizier_cone(
        "J/A+A/678/A151/catalog",
        wise_position,
        "Source,RAJ2000,DEJ2000,Ftot,e_Ftot,RAOdeg,DEOdeg,r_RAOdeg,FlagQual,zphot",
    )
    radio_table = read_catalog(lotss_url)
    radio, = radio_table[radio_table["Source"] == RADIO_NAME]
    radio_position = SkyCoord(radio["RAJ2000"], radio["DEJ2000"], unit="deg")
    lotss_optical_position = SkyCoord(radio["RAOdeg"], radio["DEOdeg"], unit="deg")

    with fits.open(download(LEGACY_URL), memmap=False) as hdus:
        tractor = hdus[1].data
        positions = SkyCoord(tractor["ra"], tractor["dec"], unit="deg")
        nearest_index = lotss_optical_position.separation(positions).argmin()
        optical = tractor[nearest_index]
        optical_position = positions[nearest_index]
        optical_object_id = int(optical["objid"])
        flux_r = float(optical["flux_r"])
        inverse_variance_r = float(optical["flux_ivar_r"])

    desi_url = vizier_cone(
        "V/161/zcatdr1", optical_position, "RAICRS,DEICRS,TargetID,z,e_z"
    )
    desi = read_catalog(desi_url)
    result = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "allwise": {
            "designation": WISE_NAME,
            "position": position_dict(wise_position),
            "galactic_latitude_deg": float(wise["glat"]),
            "photometric_quality": str(wise["ph_qual"]),
            "artifact_flags": str(wise["cc_flags"]),
            "bands": wise_bands,
            "w1_minus_w4_vega_mag": round(w1 - w4, 3),
            "w4_over_w1_nominal_flux_density": nominal_flux_ratio,
            "w4_over_w1_if_zero_points_are_ignored": 10 ** (0.4 * (w1 - w4)),
            "published_hot_dog_color_cuts": {
                "w1_and_w3_branch": w1 > 17.4 and w3 < 10.6 and w2 - w3 > 5.3,
                "w1_and_w4_branch": w1 > 17.4 and w4 < 7.7 and w2 - w4 > 8.2,
            },
        },
        "lotss_dr2": {
            "source": RADIO_NAME,
            "position": position_dict(radio_position),
            "separation_from_wise_arcsec": radio_position.separation(wise_position).arcsec,
            "flux_density_144_mhz_mjy": float(radio["Ftot"]),
            "flux_density_error_mjy": float(radio["e_Ftot"]),
            "optical_position": position_dict(lotss_optical_position),
            "optical_match_method": str(radio["r_RAOdeg"]),
            "photometric_redshift": float(radio["zphot"]),
            "redshift_quality_flag": int(radio["FlagQual"]),
        },
        "legacy_surveys_dr10": {
            "brick": LEGACY_BRICK,
            "object_id": optical_object_id,
            "position": position_dict(optical_position),
            "separation_from_wise_arcsec": optical_position.separation(wise_position).arcsec,
            "separation_from_lotss_optical_arcsec": optical_position.separation(
                lotss_optical_position
            ).arcsec,
            "r_flux_nanomaggies": flux_r,
            "r_flux_inverse_variance": inverse_variance_r,
            "r_ab_mag": 22.5 - 2.5 * math.log10(flux_r),
            "r_snr": flux_r * math.sqrt(inverse_variance_r),
        },
        "desi_dr1": {
            "center": position_dict(optical_position),
            "radius_arcsec": CROSS_MATCH_RADIUS_ARCSEC,
            "catalog_rows": len(desi),
        },
        "source_urls": {
            "allwise": WISE_URL,
            "lotss_dr2": lotss_url,
            "legacy_surveys_dr10": LEGACY_URL,
            "desi_dr1": desi_url,
        },
    }
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
