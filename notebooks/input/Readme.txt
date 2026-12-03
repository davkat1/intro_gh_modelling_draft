Copyright (c) 2026 David Katzin, Wageningen Research Foundation
SPDX-License-Identifier: BSD-3-Clause-Clear

Weather data from Bleiswijk, The Netherlands. From 20/10/2009 at 00:00, until 07/02/2010 at 23:55.

- Bleiswijk_from_20091020.csv:
	Downloaded from:
		https://github.com/davkat1/GreenLight/blob/main/greenlight/models/katzin_2021/input_data/test_data/Bleiswijk_from_20091020.csv
	See Metadata_Bleiswijk_from_20091020.txt for more information

- Crop_model_input_Bleiswijk_from_20091020.csv:
	A modified version of Bleiswijk_from_20091020.csv
	The column iGlob - Outdoor global solar radiation in W/m2
	Was modified to Iw - Outdoor solar PAR radiation in W/m2
	By multiplying iGlob by 0.5
	
- Tunnel_model_input_Bleiswijk_from_20091020.csv:
	A modified version of Bleiswijk_from_20091020.csv
	The column tSoOut has been renamed as tOut
	The column iGlob has been renamed as iSun
	The columns vpOut, co2Out, wind, dayRadSum, isDay, isDaySmooth, hElevation have been removed