import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd
    from os import scandir

    plt.style.use('default')
    jpk_filepath = '//ubuntu/jpkuser-data/'
    return jpk_filepath, mo, np, pd, plt, scandir


@app.cell
def _(jpk_filepath, mo, scandir):
    # jpk folder browser

    jpk_ws_list = []

    try:
        _fl = scandir(path=jpk_filepath)
    except:
        print('Couldnt connect to jpk pc')
    else:
        with _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and not _entry.is_file():
                    jpk_ws_list.append(_entry.name)
    jpk_ws_list.sort(reverse=True)
    jpk_ws_dropdown = mo.ui.dropdown(options=jpk_ws_list,label='JPK Workspace',searchable=True)
    return (jpk_ws_dropdown,)


@app.cell
def _(jpk_filepath, jpk_ws_dropdown, mo, scandir):
    # jpk file browser
    jpk_file_list = []
    if jpk_ws_dropdown.value is not None:
        with scandir(path=jpk_filepath+jpk_ws_dropdown.value) as _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and _entry.is_file():
                    jpk_file_list.append(_entry.name)
    jpk_file_list.sort(reverse=True)
    jpk_file_dropdown = mo.ui.dropdown(options=jpk_file_list,label='JPK File',full_width=False,searchable=True)
    return jpk_file_dropdown, jpk_file_list


@app.cell
def _(mo):
    jpk_load = mo.ui.run_button(label='Load JPK file')
    return (jpk_load,)


@app.cell
def _(jpk_file_dropdown, jpk_load, jpk_ws_dropdown, mo):
    mo.vstack(
        [
         mo.hstack([jpk_ws_dropdown,jpk_file_dropdown,jpk_load],justify='start',align='stretch')
        ],gap=1,heights='equal'
    )
    return


@app.cell
def _(jpk_file_list, jpk_filepath, jpk_ws_dropdown, np, pd):
    kpfm_amps = []
    kpfm_means = []
    kpfm_stds = []
    phase_means = []
    phase_stds = []
    for scan in jpk_file_list:
        if scan[0:2]=="40":
            kpfm_amps.append(float(scan[scan.find('_',3)+1:scan.find('V')]))
            scan_data = pd.read_csv(jpk_filepath+jpk_ws_dropdown.value+"/"+scan,skiprows=6,sep=' ',skipinitialspace=True,names=['Time (s)','Phase', 'Prec-7 (V)'])
            kpfm_means.append(np.mean(scan_data['Prec-7 (V)']))
            kpfm_stds.append(np.std(scan_data['Prec-7 (V)']))
            phase_means.append(np.mean(scan_data['Phase']))
            phase_stds.append(np.std(scan_data['Phase']))
    return kpfm_amps, kpfm_means, kpfm_stds, phase_means, phase_stds


@app.cell
def _(kpfm_amps, kpfm_means, kpfm_stds, np, phase_means, phase_stds, plt):
    sensitivity = 12.58 #nm/V

    _fig,_ax1 = plt.subplots()
    _ax1.errorbar(np.array(kpfm_amps)*sensitivity,kpfm_means,yerr=kpfm_stds,linestyle='')
    _ax1.set_xlabel('Drive Amplitude (nm)')
    _ax1.set_ylabel('Demod 2 R (V)',color='C0')

    _ax2 = _ax1.twinx()
    _ax2.errorbar(np.array(kpfm_amps)*sensitivity,phase_means,yerr=phase_stds,color='r',linestyle='')
    _ax2.set_ylabel('Phase',color = 'r')
    plt.title('Variable Setpoint (40% of drive amplitude)')
    plt.show()
    return


if __name__ == "__main__":
    app.run()
