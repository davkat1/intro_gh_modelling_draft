"""
Create a function for displaying dicts in an aesthetic way.
Consider the option of a nested dict (like a GreenLight model definition)
or a "flat" dict (just keys and values)
"""

import pandas as pd

def display_dict(d, dict_type="nested"):
    """
    Below, some dictionaries will be defined in the standard
    GreenLight format for describing models.
    This functions displays such dictionaries in a nicely
    readable format
    """
    if dict_type == "nested":
        df = pd.DataFrame.from_dict(d, orient="index")
        df.index.name = "Variable"
    elif dict_type == "flat":
        df = pd.DataFrame.from_dict(d, orient="index", columns=[""])
    print(df)


"""
Solution 12: a "tunnel" greenhouse definition dict with description, unit, type, definition, and reference
"""

tunnel_def = {
    "tau": {
        "description": "Transmissivity (hemispherical) of the cover for sun radiation",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.2 & Table 3.1",
        "definition": "0.8",
        "type": "const"
    },
    "iSun": {
        "description": "Solar radiation",
        "unit": "W/m2",
        "reference": "Stanghellini (2019), Eq. 3.2",
        "definition": "700",
        "type": "input"
    },
    "fTunnelSky": {
        "description": "View factor between tunnel and sky",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.5 & pg. 70",
        "definition": "0.5",
        "type": "const"
    },
    "epsilonCover": {
        "description": "Emissivity of the cover, including effect of screen(s)",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.3 & Section 3.2.1",
        "definition": "1",
        "type": "const"
    },
    "alphaR": {
        "description": "Apparent transfer coefficient for thermal radiation",
        "unit": "W m**-2 K**-1",
        "reference": "Stanghellini (2019), Eq. 3.6 & paragraph following",
        "definition": "6",
        "type": "const"
    },
    "tTunnel": {
        "description": "Temperature of the unventilated greenhouse",
        "unit": "°C",
        "reference": "Stanghellini (2019), Eq. 3.9 (rearranged to isolate tTunnel)",
        "type": "aux",
        "definition": "("
                      "tau * iSun "
                      "+ fTunnelSky * epsilonCover * alphaR * tSky "
                      "+ aCoverOverSoil * alphaCover * tOut "
                      "+ tSoil * (fTunnelSoil * epsilonSoil * alphaR + alphaSoil)"
                      ") / ( "
                      "fTunnelSky * epsilonCover * alphaR "
                      "+ aCoverOverSoil * alphaCover "
                      "+ fTunnelSoil * epsilonSoil * alphaR "
                      "+ alphaSoil "
                      ")"
    },
    "tSky": {
        "description": "Apparent temperature of the sky (depends, among other things, on cloudiness)",
        "unit": "°C",
        "reference": "Stanghellini (2019), Eq. 3.9",
        "definition": "0",
        "type": "input"
    },
    "aCoverOverSoil": {
        "description": "Ratio between cover surface area and soil surface area",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.9. The variables aCover and aSoil are combined to one ratio",
        "definition": "1.2",
        "type": "const"
    },
    "alphaCover": {
        "description": "Heat transfer coefficient of the cover material (including possible screens)",
        "unit": "W/m2/K",
        "reference": "Stanghellini (2019), Eq. 3.7",
        "definition": "4",
        "type": "const"
    },
    "tOut": {
        "description": "Temperature of the air outside the greenhouse",
        "unit": "°C",
        "reference": "Stanghellini (2019), Eq. 3.9",
        "definition": "20",
        "type": "input"
    },
    "fTunnelSoil": {
        "description": "View factor between tunnel and soil",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.5 & pg. 70",
        "definition": "0.5",
        "type": "const"
    },
    "epsilonSoil": {
        "description": "Emissivity of the soil, including possible effect of mulch",
        "unit": "-",
        "reference": "Stanghellini (2019), Eq. 3.3 & Section 3.2.1",
        "definition": "1",
        "type": "const"
    },
        "tSoil": {
        "description": "Temperature of the soil surface",
        "unit": "°C",
        "reference": "Stanghellini (2019), Eq. 3.9",
        "definition": "35",
        "type": "input"
    },
    "alphaSoil": {
        "description": "Heat transfer coefficient of the soil (including possible mulches)",
        "unit": "W/m2/K",
        "reference": "Stanghellini (2019), Eq. 3.68",
        "definition": "4",
        "type": "const"
    }
}

# Display the above dict
display_dict(tunnel_def)

# Import package for retrieving files from online locations
from urllib.request import urlretrieve

# Name of the remote file
data_file = "Tunnel_model_input_Bleiswijk_from_20091020.csv"

# The URL of the remote location of the file
url = "https://raw.githubusercontent.com/davkat1/intro_gh_modelling_draft/refs/heads/main/notebooks/input/"

# Retrieve the file from the remote location (url + data_file)
# And place it locally as data_file
urlretrieve(url + data_file, data_file)

# Load the local file to a pandas DataFrame, with 3 header lines
weather_df = pd.read_csv(data_file, header=[0,1,2])

# Display the dataframe
print(weather_df)

"""
Add a key "dummy" to the dict tunnel_def
This is a dummy variable of type state which ensures the input data is read correctly
"""

tunnel_def["dummy"] = {
    "type": "state",
    "definition": "0",
    "init": "0",
    "reference": "Dummy state variable added for correct input reading. see https://github.com/davkat1/GreenLight/issues/28"
}

display_dict(tunnel_def)

"""
Create a GreenLight object with the "tunnel" greenhouse model definition and with input data. Then run the model
"""

# Import the GreenLight package
import greenlight
import os

# Create a new GreenLight object. The input prompt is the dict tunnel_def, followed by data_file
tunnel_mdl = greenlight.GreenLight(input_prompt=[tunnel_def, os.path.abspath(data_file)])

# Run the model
tunnel_mdl.run()

print(tunnel_mdl.full_sol)