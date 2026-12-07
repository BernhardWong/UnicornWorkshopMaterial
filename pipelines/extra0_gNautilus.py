"""Isolate a 10 Hz sine from noise with a 9-11 Hz bandpass.

The generator's noise is broadband, so the scope shows the filter doing
the work: a clean 10 Hz wave where the unfiltered signal looks ragged.

Requires: pip install gpype[gui]
Run: python example_basic_bandpass.py
"""

import gpype as gp

if __name__ == "__main__":

    # main app
    app = gp.MainApp()

    # pipeline
    p = gp.Pipeline()

    # Define the serial numbers for the BCI Core and gNautilus devices
    gNautlius_serials = ["NP-2023.01.01"]

    # Create BCI Core and gNautilus sources
    source_gNautilus = gp.GNautilus(serial=gNautlius_serials[0], enable_oscar=False, sampling_rate=250)

    # scope
    scope_gNautilus = gp.TimeSeriesScope(amplitude_limit=100, time_window=10, name=gNautlius_serials[0] + " Scope")
    
    # connect nodes
    p.connect(source_gNautilus, scope_gNautilus)

    # add widgets
    app.add_widget(scope_gNautilus, grid_positions=[1])

    # start pipeline and main app
    p.start()

    # Start the GUI event loop
    app.run()

    # When the GUI is closed, stop the pipeline
    p.stop()    
