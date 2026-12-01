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

    # signal generator
    # source = gp.Generator(
    #     sampling_rate=250,
    #     channel_count=4,
    #     signal_frequency=10,
    #     signal_amplitude=1,
    #     signal_shape="sine",
    #     noise_amplitude=10,
    #     frame_size=10,
    # )

    # BCI Core-4/8 - real-time EEG acquisition from either device
    source1 = gp.BCICore(serial="U4-2025.10.24", enable_oscar=False, channel_selection=range(4))
    source2 = gp.BCICore(serial="U4-2025.10.45", enable_oscar=False, channel_selection=range(4))

    # scope
    scope1 = gp.TimeSeriesScope(amplitude_limit=100, time_window=10)
    scope2 = gp.TimeSeriesScope(amplitude_limit=100, time_window=10)

    # connect nodes
    p.connect(source1, scope1)
    p.connect(source2, scope2)

    # add widgets
    app.add_widget(scope1)
    app.add_widget(scope2)

    # start pipeline and main app
    p.start()

    # Start the GUI event loop
    app.run()

    # When the GUI is closed, stop the pipeline
    p.stop()    
