"""Isolate a 10 Hz sine from noise with a 9-11 Hz bandpass.

The generator's noise is broadband, so the scope shows the filter doing
the work: a clean 10 Hz wave where the unfiltered signal looks ragged.

Requires: pip install gpype[gui]
Run: python example_basic_bandpass.py
"""

import gpype as gp

if __name__ == "__main__":

    # main app
    app = gp.MainApp(grid_size= [2, 2])

    # pipeline
    p = gp.Pipeline()

    # Define the serial numbers for the BCI Core and gNautilus devices
    bci_core_serials = ["U4-2025.10.23", "U4-2025.10.24", "U4-2025.10.45"]
    gNautlius_serials = ["NP-2023.01.01"]

    # Create BCI Core and gNautilus sources
    source_bci_core1 = gp.BCICore(serial=bci_core_serials[0], enable_oscar=True, channel_selection=range(4))
    source_bci_core2 = gp.BCICore(serial=bci_core_serials[1], enable_oscar=True, channel_selection=range(4))
    source_bci_core3 = gp.BCICore(serial=bci_core_serials[2], enable_oscar=True, channel_selection=range(4))
    source_gNautilus = gp.GNautilus(serial=gNautlius_serials[0], enable_oscar=True, sampling_rate=250)

    # scope
    scope_gNautilus = gp.TimeSeriesScope(amplitude_limit=100, time_window=10, name=gNautlius_serials[0] + " Scope")
    scope_bci_core1 = gp.TimeSeriesScope(amplitude_limit=100, time_window=10, name=bci_core_serials[0] + " Scope")
    scope_bci_core2 = gp.TimeSeriesScope(amplitude_limit=100, time_window=10, name=bci_core_serials[1] + " Scope")
    scope_bci_core3 = gp.TimeSeriesScope(amplitude_limit=100, time_window=10, name=bci_core_serials[2] + " Scope")

    # connect nodes
    p.connect(source_gNautilus, scope_gNautilus)
    p.connect(source_bci_core1, scope_bci_core1)
    p.connect(source_bci_core2, scope_bci_core2)
    p.connect(source_bci_core3, scope_bci_core3)

    # add widgets
    app.add_widget(scope_gNautilus, grid_positions=[1])
    app.add_widget(scope_bci_core1, grid_positions=[2])
    app.add_widget(scope_bci_core2, grid_positions=[3])
    app.add_widget(scope_bci_core3, grid_positions=[4])

    # start pipeline and main app
    p.start()

    # Start the GUI event loop
    app.run()

    # When the GUI is closed, stop the pipeline
    p.stop()    
