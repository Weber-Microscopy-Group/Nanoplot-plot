import marimo

__generated_with = "0.20.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import math
    import os
    from tempfile import TemporaryDirectory

    import numpy

    from phasorpy.filter import phasor_filter_median, phasor_threshold
    from phasorpy.lifetime import phasor_calibrate, phasor_to_apparent_lifetime
    from phasorpy.phasor import phasor_from_signal, phasor_transform
    from phasorpy.plot import (
        plot_histograms,
        plot_phasor,
        plot_phasor_image,
        plot_signal_image,
    )

    from phasorpy.io import signal_from_ptu



    return (
        phasor_from_signal,
        phasor_threshold,
        phasor_transform,
        plot_phasor,
        plot_signal_image,
        signal_from_ptu,
    )


@app.cell
def _():
    filepath = 'C:\\Users\\MT-User\\Documents\\SPT Workspaces\\Lukas.sptw\\'
    filename = 'taotest4.ptu'
    return filename, filepath


@app.cell
def _(filename, filepath, plot_signal_image, signal_from_ptu):
    signal = signal_from_ptu(filepath+filename, channel=0, frame=0)

    plot_signal_image(signal, xlabel='delay time (ns)', title=filename)
    return (signal,)


@app.cell
def _(
    filename,
    phasor_from_signal,
    phasor_threshold,
    phasor_transform,
    plot_phasor,
    signal,
):
    frequency = signal.attrs['frequency']
    #assert frequency == attrs['frequency']  # frequency matches LIF metadata

    mean, real, imag = phasor_from_signal(signal)

    real, imag = phasor_transform(
        real, imag#, -math.radians(reference_phase), 1 / reference_modulation
    )

    mean, real, imag = phasor_threshold(mean, real, imag)#, mean_min=intensity_min)

    plot_phasor(
        real,
        imag,
        frequency=frequency,
        cmin=10,
        title=f'{filename} ({frequency} MHz)',
    )
    return


if __name__ == "__main__":
    app.run()
