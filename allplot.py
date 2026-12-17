import marimo

__generated_with = "0.24.0"
app = marimo.App(width="columns", layout_file="layouts/allplot.grid.json")


@app.cell(hide_code=True)
def _(mo):
    # headings use the same font as the rest of the ui
    mo.vstack([
        mo.Html('<style>:root{--marimo-heading-font:"PT Sans",sans-serif}</style>'),
        mo.md("""
    # Allplot

    Plot PQ, HS and JPK measurements in one place.

    JPK data is assumed to be collected from a scanning region centered on the optics.
    """)
    ],gap=0)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## Load data

    | Source | Instrument | File types |
    |:---|:---|:---|
    | **PQ** | PicoQuant TR-PL | `.ptu`, `.pqres` (OTCSPC = TRPL curve, OTrace = time trace) |
    | **HS** | Photon etc. hyperspectral | `.h5` |
    | **JPK** | JPK AFM | `.jpk`, `.jpk-qi-image`, `.gwy`, `.out` (real time scan) |
    """)
    return


@app.cell(hide_code=True)
def _(connect_error_callout, mo, reload_connection_error_list):
    reload_connection_error_list
    mo.hstack(connect_error_callout,justify='start')
    return


@app.cell(hide_code=True)
def _(
    control_grid,
    dir_refresh,
    hs_file_dropdown,
    hs_load,
    hs_usr_dropdown,
    hs_ws_dropdown,
    jpk_file_dropdown,
    jpk_load,
    jpk_ws_dropdown,
    mo,
    pq_file_dropdown,
    pq_load,
    pq_ws_dropdown,
):
    # hs user and workspace dropdowns, each takes half of the workspace column
    _hs_folders = mo.Html(f'<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px"><div>{hs_usr_dropdown}</div><div>{hs_ws_dropdown}</div></div>')

    mo.vstack([
        mo.hstack([mo.md('### Quick load'),dir_refresh],align='center'),
        control_grid(
            ['Source','Workspace','File',''],
            [
                ['PQ',pq_ws_dropdown,pq_file_dropdown,pq_load],
                ['HS',_hs_folders,hs_file_dropdown,hs_load],
                ['JPK',jpk_ws_dropdown,jpk_file_dropdown,jpk_load],
            ],
            ['50px','minmax(200px,1fr)','minmax(140px,1fr)','120px']
        )
    ])
    return


@app.cell(hide_code=True)
def _(browser_load_button, browser_path, free_filebrowser, mo):
    mo.vstack([
        mo.md('### Browse files'),
        browser_path,
        free_filebrowser,
        browser_load_button
    ])
    return


@app.cell(hide_code=True)
def _(clear_data_button, loaded_data_table, mo):
    mo.vstack([
        mo.md('### Loaded data'),
        loaded_data_table,
        clear_data_button
    ])
    return


@app.cell(hide_code=True)
def _(iaf_ax, mo):
    mo.accordion(
        {'Show data collection areas':mo.ui.matplotlib(axes=iaf_ax)}
    )
    return


@app.cell(hide_code=True)
def _(
    afm_proccess_channel_dd,
    afm_proccess_dd,
    afm_process_button,
    control_grid,
    diff_button,
    diff_channel_dd_1,
    diff_channel_dd_2,
    diff_dd_1,
    diff_dd_2,
    diff_message,
    diff_wvl_1,
    diff_wvl_2,
    gaus_filt_button,
    gaus_filt_channel_dd,
    gaus_filt_dd,
    gaus_filt_sigma_input,
    gaus_filt_wvl,
    mo,
    switch_align,
    switch_floor,
    switch_level,
):
    # wavelengths are only shown when the channel is 'Wavelength'
    _widths = ['minmax(150px,2fr)','minmax(150px,2fr)','110px','110px','130px']

    mo.vstack([
        mo.md('## Processing'),

        mo.md('### AFM correction'),
        control_grid(['File','Channel'],[[afm_proccess_dd,afm_proccess_channel_dd]],['minmax(150px,1fr)','minmax(150px,1fr)']),
        mo.hstack([mo.hstack([switch_level,switch_align,switch_floor],justify='start',gap=1.5),afm_process_button],align='center',wrap=True),

        mo.md('### Gaussian filter'),
        control_grid(
            ['File','Channel','Wavelength (nm)','Sigma (pixels)',''],
            [[gaus_filt_dd,gaus_filt_channel_dd,gaus_filt_wvl if gaus_filt_channel_dd.value == 'Wavelength' else '–',gaus_filt_sigma_input,gaus_filt_button]],
            _widths
        ),

        mo.md('### Difference (A - B, saved to file A)'),
        control_grid(
            ['','File','Channel','Wavelength (nm)',''],
            [
                ['A',diff_dd_1,diff_channel_dd_1,diff_wvl_1 if diff_channel_dd_1.value == 'Wavelength' else '–',''],
                ['B',diff_dd_2,diff_channel_dd_2,diff_wvl_2 if diff_channel_dd_2.value == 'Wavelength' else '–',diff_button],
            ],
            ['20px','minmax(150px,2fr)','minmax(150px,2fr)','110px','130px']
        ),
        diff_message
    ])
    return


@app.cell(hide_code=True)
def _(
    control_grid,
    mo,
    num_plots,
    plot_button,
    plot_cbarlabel_list,
    plot_cbarlims_max,
    plot_cbarlims_min,
    plot_channel_list,
    plot_cmap_list,
    plot_list,
    plot_scalebar_list,
    plot_title_list,
    same_area_switch,
):
    # one row for each image, the wavelength can only be set for hs data
    # the wavelength column is always shown, the dropdowns can show the wrong values if the columns move
    _rows = []
    for _idx, _channel in enumerate(plot_channel_list):
        _wvl = '–'
        if isinstance(_channel,list):
            _channel, _wvl = _channel
        elif isinstance(_channel,str):
            _channel = 'Select a file'
        _rows.append([str(_idx+1),plot_list[_idx],_channel,_wvl,plot_cmap_list[_idx],plot_title_list[_idx],plot_cbarlabel_list[_idx],plot_cbarlims_min[_idx],plot_cbarlims_max[_idx],plot_scalebar_list[_idx]])

    mo.vstack([
        mo.md('## Image plotting'),
        num_plots,
        control_grid(
            ['','File','Channel','Wavelength (nm)','Colormap','Title','Colorbar label','Colorbar min','Colorbar max','Scale bar (µm)'],
            _rows,
            ['15px','minmax(130px,2fr)','minmax(110px,1.5fr)','110px','100px','minmax(90px,1fr)','minmax(90px,1fr)','85px','85px','95px']
        ),
        mo.md('<small>Wavelength is only for HS data, with the "Wavelength" channel. Scale bar 0 = no scale bar.</small>'),
        same_area_switch,
        plot_button
    ])
    return


@app.cell
def _(plot_fig):
    plot_fig
    return


@app.cell(hide_code=True)
def _(
    control_grid,
    mo,
    trpl_colors,
    trpl_fit_button,
    trpl_fit_curve,
    trpl_fit_file,
    trpl_fit_message,
    trpl_labels,
    trpl_log,
    trpl_normalise,
    trpl_plot_button,
    trpl_select,
    trpl_shift,
    trpl_show_fits,
    trpl_show_taus,
    trpl_xmax,
    trpl_xmin,
    trpl_ymax,
    trpl_ymin,
):
    mo.vstack([
        mo.md('## TRPL curve plotting'),

        mo.md('### Add fit (optional)'),
        control_grid(['TRPL curve','Fit file',''],[[trpl_fit_curve,trpl_fit_file,trpl_fit_button]],['minmax(150px,1fr)','minmax(150px,1fr)','120px']),
        trpl_fit_message,

        mo.md('### Plot curves'),
        trpl_select,
        control_grid(
            ['File','Legend label','Color'],
            [[_name,trpl_labels[_name],trpl_colors[_name]] for _name in trpl_select.value],
            ['minmax(150px,1fr)','minmax(150px,1fr)','120px']
        ) if trpl_select.value else mo.md(''),
        control_grid(['x min (ns)','x max (ns)','y min','y max'],[[trpl_xmin,trpl_xmax,trpl_ymin,trpl_ymax]],['100px']*4),
        mo.hstack([trpl_normalise,trpl_log,trpl_shift,trpl_show_fits,trpl_show_taus],justify='start',gap=1.5,wrap=True),
        trpl_plot_button
    ])
    return


@app.cell
def _(trpl_fig):
    trpl_fig
    return


@app.cell(hide_code=True)
def _(
    control_grid,
    mo,
    trace_colors,
    trace_labels,
    trace_num,
    trace_plot_button,
    trace_select,
    trace_titles,
    trace_xmax,
    trace_xmin,
    trace_ymax,
    trace_ymin,
):
    mo.vstack([
        mo.md('## Time trace and real time scan plotting'),
        trace_num,
        control_grid(
            ['','File: channel','Color','Title','y label','x min (s)','x max (s)','y min','y max'],
            [[str(_idx+1)]+list(_row) for _idx,_row in enumerate(zip(trace_select,trace_colors,trace_titles,trace_labels,trace_xmin,trace_xmax,trace_ymin,trace_ymax))],
            ['15px','minmax(150px,2fr)','110px','minmax(90px,1fr)','minmax(110px,1fr)','75px','75px','75px','75px']
        ),
        trace_plot_button
    ])
    return


@app.cell
def _(trace_fig):
    trace_fig
    return


@app.cell(hide_code=True)
def _(
    control_grid,
    hist_bins,
    hist_channels,
    hist_colors,
    hist_files,
    hist_labels,
    hist_num,
    hist_plot_button,
    hist_xlabel,
    hist_xmax,
    hist_xmin,
    hist_ymax,
    hist_ymin,
    mo,
):
    mo.vstack([
        mo.md('## Histogram plotting'),
        hist_num,
        control_grid(
            ['','File','Channel','Legend label','Color'],
            [[str(_idx+1)]+list(_row) for _idx,_row in enumerate(zip(hist_files,hist_channels,hist_labels,hist_colors))],
            ['15px','minmax(150px,2fr)','minmax(130px,1.5fr)','minmax(130px,1.5fr)','110px']
        ),
        control_grid(['Bins','x label','x min','x max','y min','y max'],[[hist_bins,hist_xlabel,hist_xmin,hist_xmax,hist_ymin,hist_ymax]],['100px','minmax(130px,220px)']+['100px']*4),
        hist_plot_button
    ])
    return


@app.cell
def _(hist_fig):
    hist_fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ## The code
    """)
    return


@app.cell
def _():
    # allplot, to plot afm, trpl and pl maps all in one place with overlay options
    # picoquant trpl = pq | photonetc hypserspectral = hs | jpk afm = jpk
    # feature list:
    #  - analyse (fastflim) and plot pq TTTR data (ptu file) x
    #  - open and plot pq analysed data (pqres file) x
    #  - open and plot hs data, optional peak position analysis x
    #  - open and plot jpk data (any channel), with basic data correction (done but no longer doing data correction) (or am i?) x
    #  - open and plot pre-corrected afm images i.e. from gwyddion x
    #  - sample data collection area visualiser x
    #  - overlay any measurements (3d?) x
    #  - interactive ui, filebrowser x, app mode etc. x

    # to do: binned h5 support, video plotting (from brians stuff?)?, custom file browser, qi things

    # there was an error loading some pqres files from afm scanned data, but only some files, keep a eye on it
    return


@app.cell
def _():
    #initilisations, packages etc

    import numpy as np
    import matplotlib.pyplot as plt
    import ptufile as ptu
    import xarray
    import h5py
    import marimo as mo
    from AFMReader.jpk import load_jpk
    import AFMReader.gwy as gwy
    import scipy as sp
    from os import scandir
    import tifffile
    import asyncio
    import pandas as pd
    from pathlib import Path

    plt.style.use('default')

    pq_filepath = 'C:\\Users\\MT-User\\Documents\\SPT Workspaces\\'
    hs_filepath = '//IM000011115/data/'
    jpk_filepath = '//ubuntu/jpkuser-data/' #sometimes can find through network name sometimes not:(
    _mode = 'not test'
    if _mode == 'test':
        pq_filepath = 'C:\\Users\\ac146901\\Documents\\nanoplot data\\test data'
        hs_filepath = 'C:\\Users\\ac146901\\Documents\\nanoplot data\\test data'
        jpk_filepath = 'C:\\Users\\ac146901\\Documents\\nanoplot data\\'
    loaded_data = {}
    return (
        Path,
        asyncio,
        gwy,
        h5py,
        hs_filepath,
        jpk_filepath,
        load_jpk,
        loaded_data,
        mo,
        np,
        pd,
        plt,
        pq_filepath,
        ptu,
        scandir,
        sp,
        tifffile,
    )


@app.cell
def _():
    # file browsing functions and buttons here
    return


@app.cell
def _(mo):
    dir_refresh = mo.ui.run_button(label='Refresh folders')
    return (dir_refresh,)


@app.cell
def _(dir_refresh):
    if dir_refresh == True:
        pass
    connect_error_callout = []
    return (connect_error_callout,)


@app.cell
def _(dir_refresh, mo, pq_filepath, scandir):
    # pq folder browser
    if dir_refresh == True:
        pass
    pq_ws_list = []
    with scandir(path=pq_filepath) as _fl:
        for _entry in _fl:
            if not _entry.name.startswith('.') and not _entry.is_file():
                pq_ws_list.append(_entry.name)
    pq_ws_list.sort(reverse=True)
    pq_ws_dropdown = mo.ui.dropdown(options=pq_ws_list,searchable=True,full_width=True)
    return (pq_ws_dropdown,)


@app.cell
def _(mo, pq_filepath, pq_ws_dropdown, scandir):
    # pq file browser
    pq_file_list = []
    if pq_ws_dropdown.value is not None:
        with scandir(path=pq_filepath+pq_ws_dropdown.value) as _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and _entry.is_file():
                    pq_file_list.append(_entry.name)
    pq_file_list.sort(reverse=True)
    pq_file_dropdown = mo.ui.dropdown(options=pq_file_list,searchable=True,full_width=True)
    return (pq_file_dropdown,)


@app.cell
def _(mo):
    pq_load = mo.ui.run_button(label='Load PQ file')
    return (pq_load,)


@app.cell
def _(connect_error_callout, dir_refresh, hs_filepath, mo, scandir):
    # hs user browser
    if dir_refresh == True:
        pass
    hs_usr_list = []

    try:
        _fl = scandir(path=hs_filepath)
    except:
        connect_error_callout.append(mo.callout(kind='warn',value='Warning: Could not connect to HS pc'))
    else:
        with _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and not _entry.is_file():
                    hs_usr_list.append(_entry.name)
    hs_usr_list.sort(reverse=True)
    hs_usr_dropdown = mo.ui.dropdown(options=hs_usr_list,searchable=True,full_width=True)
    return (hs_usr_dropdown,)


@app.cell
def _(hs_filepath, hs_usr_dropdown, mo, scandir):
    # hs folder browser
    hs_ws_list = []
    if hs_usr_dropdown.value is not None:
        with scandir(path=hs_filepath+hs_usr_dropdown.value) as _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and not _entry.is_file():
                    hs_ws_list.append(_entry.name)
    hs_ws_list.sort(reverse=True)
    hs_ws_dropdown = mo.ui.dropdown(options=hs_ws_list,searchable=True,full_width=True)
    return (hs_ws_dropdown,)


@app.cell
def _(hs_filepath, hs_usr_dropdown, hs_ws_dropdown, mo, scandir):
    # hs file browser
    hs_file_list = []
    if hs_ws_dropdown.value is not None:
        with scandir(path=hs_filepath+hs_usr_dropdown.value+'/'+hs_ws_dropdown.value) as _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and _entry.is_file():
                    hs_file_list.append(_entry.name)
    hs_file_list.sort(reverse=True)
    hs_file_dropdown = mo.ui.dropdown(options=hs_file_list,searchable=True,full_width=True)
    return (hs_file_dropdown,)


@app.cell
def _(hs_filepath, mo):
    try:
        hs_file_browser_new = mo.ui.file_browser(label='select HS file',initial_path=hs_filepath)
    except (ValueError,OSError):
        hs_file_browser_new = None
        mo.output.append(mo.callout(kind='warn',value='Warning: Could not connect to HS pc'))
    return


@app.cell
def _(mo):
    hs_load = mo.ui.run_button(label='Load HS file')
    return (hs_load,)


@app.cell
def _(connect_error_callout, dir_refresh, jpk_filepath, mo, scandir):
    # jpk folder browser
    if dir_refresh == True:
        pass
    jpk_ws_list = []

    try:
        _fl = scandir(path=jpk_filepath)
    except:
        connect_error_callout.append(mo.callout(kind='warn',value='Warning: Could not connect to JPK pc'))
    else:
        with _fl:
            for _entry in _fl:
                if not _entry.name.startswith('.') and not _entry.is_file():
                    jpk_ws_list.append(_entry.name)
    jpk_ws_list.sort(reverse=True)
    jpk_ws_dropdown = mo.ui.dropdown(options=jpk_ws_list,searchable=True,full_width=True)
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
    jpk_file_dropdown = mo.ui.dropdown(options=jpk_file_list,searchable=True,full_width=True)
    return (jpk_file_dropdown,)


@app.cell
def _(mo):
    jpk_load = mo.ui.run_button(label='Load JPK file')
    return (jpk_load,)


@app.cell
def _():
    reload_connection_error_list = True
    return (reload_connection_error_list,)


@app.cell
def _(hs_filepath, jpk_filepath, mo, pq_filepath):
    ## Custom file browser stuff

    browser_path = mo.ui.dropdown({'PQ':pq_filepath,'HS':hs_filepath,'JPK':jpk_filepath},label='Jump to folder',allow_select_none=False,value='PQ')
    return (browser_path,)


@app.cell
def _(mo):
    browser_load_button = mo.ui.run_button(label='Load selected files')
    return (browser_load_button,)


@app.cell
def _(
    browser_load_button,
    free_filebrowser,
    load_gwy_file,
    load_hs_file,
    load_jpk_file,
    load_pqres_file,
    load_ptu_file,
    load_rts_file,
    loaded_data,
    mo,
    set_table_refresh,
):
    mo.stop(not browser_load_button.value)
    mo.stop(not isinstance(free_filebrowser,mo.ui.file_browser)) # no browser if the pc is offline

    for _file in free_filebrowser.value:

        _filename = _file.name
        _filepath = _file.path

        if file_ext(_filename) == 'h5':
            loaded_data[_filename] = load_hs_file(_filepath)

        if file_ext(_filename) == 'ptu':
            loaded_data[_filename] = load_ptu_file(_filepath)

        if file_ext(_filename) == 'pqres':
            loaded_data[_filename] = load_pqres_file(_filepath)

        if file_ext(_filename) == 'jpk':
            loaded_data[_filename] = load_jpk_file(_filepath)

        if file_ext(_filename) == 'jpk-qi-image':
            loaded_data[_filename] = load_jpk_file(_filepath)

        if file_ext(_filename) == 'gwy':
            loaded_data[_filename] = load_gwy_file(_filepath)

        if file_ext(_filename) == 'out':
            loaded_data[_filename] = load_rts_file(_filepath)

    set_table_refresh(True)
    return


@app.cell
def _(browser_path, dir_refresh, mo):
    if dir_refresh == True:
        pass

    try:
        free_filebrowser = mo.ui.file_browser(initial_path=browser_path.value)
    except (ValueError,OSError):
        # shown in place of the browser, press refresh folders to try again
        free_filebrowser = mo.callout(kind='warn',value='Warning: Could not connect to '+browser_path.selected_key+' pc')
    return (free_filebrowser,)


@app.cell
def _():
    # Loading data ui section
    return


@app.cell
def _(mo):
    clear_data_button = mo.ui.run_button(label='Clear selected data')
    return (clear_data_button,)


@app.cell
def _(mo):
    table_refresh , set_table_refresh = mo.state(False) #state used to refresh the table when data is added or removed (True = refresh)
    return set_table_refresh, table_refresh


@app.cell
def _(mo):
    channel_refresh , set_channel_refresh = mo.state(False) #state used to update the histogram channels when a processed channel is added
    return channel_refresh, set_channel_refresh


@app.cell
def _(loaded_data, mo, table_refresh):
    # building a table of data names and types on refresh
    table_refresh
    loaded_data_ui_list = []

    for _data in loaded_data:
        loaded_data_ui_list.append({'File Name':_data,'Data Type':type(loaded_data[_data]).__name__})

    loaded_data_table = mo.ui.table(data=loaded_data_ui_list)
    return (loaded_data_table,)


@app.cell
def _(clear_data_button, loaded_data, loaded_data_table, mo):
    # removing data when clear data is pressed
    mo.stop(not clear_data_button.value) #not sure if this does anything

    if clear_data_button.value == True:
        for dname in loaded_data_table.value: 
            del loaded_data[dname['File Name']]
    return


@app.cell
async def _(asyncio, clear_data_button, set_table_refresh):
    # refreshing table after data is removed, has to be in a seperate cell without a reference to the table to stop it looping infintely
    if clear_data_button.value == True:
        await asyncio.sleep(1)
        set_table_refresh(True)
    return


@app.cell
def _(image_data_names, loaded_data, mo, np, plt, table_refresh):
    # visualisiation of the imaging area for each measurement
    table_refresh
    def create_box(coords,**kwargs):
        """outputs a matplot rectangle patch based on measurement coordinates"""
        box_size = [np.max(coords[0])-np.min(coords[0]),np.max(coords[1])-np.min(coords[1])]
        box = (0-box_size[0]/2,0-box_size[1]/2,box_size[0],box_size[1])
        return plt.Rectangle((box[0],box[1]),box[2],box[3],**kwargs)


    imaging_area_fig, iaf_ax = plt.subplots(figsize=(14,5))
    iaf_sizes = [] #um
    iaf_size = 1000 #um
    iaf_ax.set_aspect(1)
    iaf_ax.set_xlabel('X (um)')
    iaf_ax.set_ylabel('Y (um)')
    for iaf_dname in image_data_names():
        if type(loaded_data[iaf_dname]).__name__ == 'jpk_data':
            iaf_colour = 'C0'
            iaf_label = 'jpk: '
        elif type(loaded_data[iaf_dname]).__name__ == 'pq_data':
            iaf_colour = 'C2'
            iaf_label = 'pq: '
        elif type(loaded_data[iaf_dname]).__name__ == 'hs_data':
            iaf_colour = 'C1'
            iaf_label = 'hs: '
        _box = create_box(loaded_data[iaf_dname].coords,fill=False,ec=iaf_colour,ls='--',label=iaf_label+iaf_dname)
        iaf_ax.add_patch(_box)
        iaf_sizes.append(np.max(loaded_data[iaf_dname].coords)-np.min(loaded_data[iaf_dname].coords))

    if iaf_sizes != []:
        iaf_size = np.max(iaf_sizes)+0.1*np.max(iaf_sizes)

    iaf_ax.set_xlim(-iaf_size/2,iaf_size/2)
    iaf_ax.set_ylim(-iaf_size/2,iaf_size/2)
    iaf_ax.legend(loc=2,bbox_to_anchor=(1.05,1))
    iaf_ax.scatter(0,0,marker='+',color='k')
    mo.output.clear()
    return (iaf_ax,)


@app.cell
def _():
    # Data analysis section (afm image correction)
    return


@app.cell
def _(mo):
    switch_level = mo.ui.switch(label="Plane level (P)")
    switch_align = mo.ui.switch(label="Align rows (A)")
    switch_floor = mo.ui.switch(label="Floor (F)")
    return switch_align, switch_floor, switch_level


@app.cell
def _(image_data_names, mo, table_refresh):
    table_refresh
    afm_proccess_dd = mo.ui.dropdown(image_data_names(),searchable=True,full_width=True)
    return (afm_proccess_dd,)


@app.cell
def _(afm_proccess_dd, loaded_data, mo):
    if afm_proccess_dd.value is not None:
        afm_proccess_channel_dd = mo.ui.dropdown(loaded_data[afm_proccess_dd.value].channels,searchable=True,full_width=True)

    else:
        afm_proccess_channel_dd = mo.ui.dropdown([],searchable=True,full_width=True)
    return (afm_proccess_channel_dd,)


@app.cell
def _(mo):
    afm_process_button = mo.ui.run_button(label='Add corrected')
    return (afm_process_button,)


@app.cell
def _(
    afm_proccess_channel_dd,
    afm_proccess_dd,
    afm_process_button,
    floor,
    loaded_data,
    median_flatten,
    mo,
    np,
    remove_tilt,
    set_channel_refresh,
    switch_align,
    switch_floor,
    switch_level,
):
    mo.stop(not afm_process_button.value)

    proccess_data = np.array(loaded_data[afm_proccess_dd.value].data[afm_proccess_channel_dd.value])
    proccess_tag = []

    if switch_level.value == True:
        proccess_data = remove_tilt(proccess_data)
        proccess_tag.append('P')

    if switch_align.value == True:
        proccess_data = median_flatten(proccess_data)
        proccess_tag.append('A')

    if switch_floor.value == True:
        proccess_data = floor(proccess_data)
        proccess_tag.append('F')

    proccess_suffix = '_'.join(proccess_tag)

    if switch_align.value or switch_level.value or switch_floor.value == True:
        loaded_data[afm_proccess_dd.value].add_data(afm_proccess_channel_dd.value+'_'+proccess_suffix,proccess_data)
        loaded_data[afm_proccess_dd.value].add_channel(afm_proccess_channel_dd.value+'_'+proccess_suffix)
        set_channel_refresh(True)
    return


@app.cell
def _(image_data_names, mo, table_refresh):
    #gaussian filter
    table_refresh
    gaus_filt_dd = mo.ui.dropdown(image_data_names(),searchable=True,full_width=True)
    return (gaus_filt_dd,)


@app.cell
def _(gaus_filt_dd, image_channels, mo):
    if gaus_filt_dd.value is not None:
        gaus_filt_channel_dd = mo.ui.dropdown(image_channels(gaus_filt_dd.value),searchable=True,full_width=True)

    else:
        gaus_filt_channel_dd = mo.ui.dropdown([],searchable=True,full_width=True)
    return (gaus_filt_channel_dd,)


@app.cell
def _(mo):
    gaus_filt_button = mo.ui.run_button(label='Add filtered')
    gaus_filt_sigma_input = mo.ui.number(value=2,step=1,full_width=True)
    return gaus_filt_button, gaus_filt_sigma_input


@app.cell
def _(mo):
    # wavelengths for hs data, only shown when the channel is 'Wavelength'
    gaus_filt_wvl = mo.ui.number(start=400,stop=1000,step=2,value=700,full_width=True)
    diff_wvl_1 = mo.ui.number(start=400,stop=1000,step=2,value=700,full_width=True)
    diff_wvl_2 = mo.ui.number(start=400,stop=1000,step=2,value=700,full_width=True)
    return diff_wvl_1, diff_wvl_2, gaus_filt_wvl


@app.cell
def _(
    gaus_filt_button,
    gaus_filt_channel_dd,
    gaus_filt_dd,
    gaus_filt_sigma_input,
    gaus_filt_wvl,
    get_image,
    loaded_data,
    mo,
    np,
    set_channel_refresh,
    sp,
):
    # guassian smoothing
    mo.stop(not gaus_filt_button.value)


    im_gaus_filt_raw, _raw_channel = get_image(gaus_filt_dd.value,gaus_filt_channel_dd.value,gaus_filt_wvl.value)

    _missing = np.isnan(im_gaus_filt_raw)
    im_gaus_filter = sp.ndimage.gaussian_filter(np.where(_missing,0,im_gaus_filt_raw), sigma=gaus_filt_sigma_input.value)
    if _missing.any():
        # average only over the measured pixels, pixels that werent measured stay empty
        _weights = sp.ndimage.gaussian_filter((~_missing).astype(float), sigma=gaus_filt_sigma_input.value)
        im_gaus_filter[_missing] = np.nan
        im_gaus_filter[~_missing] /= _weights[~_missing]

    _channel = _raw_channel+f'_gaussian_{gaus_filt_sigma_input.value:g}' # sigma in the name so different sigmas can be compared
    loaded_data[gaus_filt_dd.value].add_data(_channel,im_gaus_filter)
    if hasattr(loaded_data[gaus_filt_dd.value],'channels') and _channel not in loaded_data[gaus_filt_dd.value].channels: # only afm data has a channel list
        loaded_data[gaus_filt_dd.value].add_channel(_channel)

    set_channel_refresh(True)
    return


@app.cell
def _(image_data_names, mo, table_refresh):
    #difference between two images
    table_refresh
    diff_dd_1 = mo.ui.dropdown(image_data_names(),searchable=True,full_width=True)
    diff_dd_2 = mo.ui.dropdown(image_data_names(),searchable=True,full_width=True)
    diff_button = mo.ui.run_button(label='Add difference')
    return diff_button, diff_dd_1, diff_dd_2


@app.cell
def _(diff_dd_1, image_channels, mo):
    diff_channel_dd_1 = mo.ui.dropdown(image_channels(diff_dd_1.value),searchable=True,full_width=True)
    return (diff_channel_dd_1,)


@app.cell
def _(diff_dd_2, image_channels, mo):
    diff_channel_dd_2 = mo.ui.dropdown(image_channels(diff_dd_2.value),searchable=True,full_width=True)
    return (diff_channel_dd_2,)


@app.cell
def _(
    diff_button,
    diff_channel_dd_1,
    diff_channel_dd_2,
    diff_dd_1,
    diff_dd_2,
    diff_wvl_1,
    diff_wvl_2,
    get_image,
    loaded_data,
    mo,
    np,
    set_channel_refresh,
):
    diff_message = mo.md('')

    if diff_button.value == True:
        if None in [diff_dd_1.value,diff_channel_dd_1.value,diff_dd_2.value,diff_channel_dd_2.value]:
            diff_message = mo.callout(kind='warn',value='Select a file and channel for both images first')
        else:
            try:
                _im_1, _name_1 = get_image(diff_dd_1.value,diff_channel_dd_1.value,diff_wvl_1.value)
                _im_2, _name_2 = get_image(diff_dd_2.value,diff_channel_dd_2.value,diff_wvl_2.value)
                if np.shape(_im_1) != np.shape(_im_2):
                    raise ValueError('Images have different numbers of pixels: '+str(np.shape(_im_1))+' and '+str(np.shape(_im_2)))
            except ValueError as _error:
                diff_message = mo.callout(kind='danger',value=str(_error))
            else:
                _channel = _name_1+' - '+_name_2+' ('+diff_dd_2.value+')'
                _data = loaded_data[diff_dd_1.value]
                _data.add_data(_channel,_im_1-_im_2)
                if hasattr(_data,'channels') and _channel not in _data.channels: # only afm data has a channel list
                    _data.add_channel(_channel)

                set_channel_refresh(True)

                _sizes = [[np.ptp(_axis) for _axis in loaded_data[_name].coords] for _name in (diff_dd_1.value,diff_dd_2.value)]
                if np.allclose(_sizes[0],_sizes[1],rtol=0.02):
                    diff_message = mo.callout(kind='success',value='Added "'+_channel+'" to '+diff_dd_1.value)
                else:
                    diff_message = mo.callout(kind='warn',value='Added "'+_channel+'" to '+diff_dd_1.value+', but the images have different scan sizes')
    return (diff_message,)


@app.cell
def _(mo):
    # Plotting data section
    num_plots = mo.ui.number(label='Number of images',start=1,step=1)
    same_area_switch = mo.ui.switch(label='Crop to same area')
    plot_button = mo.ui.run_button(label='Plot images')
    return num_plots, plot_button, same_area_switch


@app.cell
def _():
    plot_picked = {'file':{},'channel':{},'wavelength':{}} # remembers what is selected in each row, so the dropdowns arent cleared when they are remade
    return (plot_picked,)


@app.cell
def _(image_data_names, mo, num_plots, plot_picked, table_refresh):
    table_refresh
    _files = image_data_names()

    def _file_dropdown(row):
        picked = plot_picked['file'].get(row)
        return mo.ui.dropdown(_files,value=picked if picked in _files else None,searchable=True,full_width=True,on_change=lambda value: plot_picked['file'].update({row:value}))

    plot_list = mo.ui.array([_file_dropdown(_idx) for _idx in range(num_plots.value)])
    return (plot_list,)


@app.cell
def _(
    channel_refresh,
    image_channels,
    loaded_data,
    mo,
    plot_list,
    plot_picked,
):
    # updating channel select based on data type
    channel_refresh

    def _channel_select(row,name):
        if name not in loaded_data:
            return ''
        channels = image_channels(name)
        picked = plot_picked['channel'].get(row)
        channel_dropdown = mo.ui.dropdown(channels,value=picked if picked in channels else None,searchable=True,full_width=True,on_change=lambda value: plot_picked['channel'].update({row:value}))

        if type(loaded_data[name]).__name__ == 'hs_data': # hs data also needs a wavelength
            wavelength = mo.ui.number(start=400,stop=1000,step=2,value=plot_picked['wavelength'].get(row,400),full_width=True,on_change=lambda value: plot_picked['wavelength'].update({row:value}))
            return [channel_dropdown,wavelength]
        return channel_dropdown

    plot_channel_list = [_channel_select(_idx,_name) for _idx,_name in enumerate(plot_list.value)]
    return (plot_channel_list,)


@app.cell
def _(mo, num_plots):
    colormap_list = ['viridis', 'plasma', 'inferno', 'magma','afmhot','Spectral_r', 'coolwarm','gray','cool_r','winter','jet']
    plot_cmap_list = mo.ui.array([mo.ui.dropdown(colormap_list,allow_select_none=False,value='viridis',full_width=True)]*num_plots.value)
    plot_cbarlabel_list = mo.ui.array([mo.ui.text(placeholder='none',full_width=True)]*num_plots.value)
    plot_title_list = mo.ui.array([mo.ui.text(placeholder='none',full_width=True)]*num_plots.value)
    plot_scalebar_list = mo.ui.array([mo.ui.number(value=0,full_width=True)]*num_plots.value)
    plot_cbarlims_min = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*num_plots.value)
    plot_cbarlims_max = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*num_plots.value)
    return (
        plot_cbarlabel_list,
        plot_cbarlims_max,
        plot_cbarlims_min,
        plot_cmap_list,
        plot_scalebar_list,
        plot_title_list,
    )


@app.cell
def _(
    get_image,
    grid_plot,
    loaded_data,
    mo,
    num_plots,
    plot_button,
    plot_cbarlabel_list,
    plot_cbarlims_max,
    plot_cbarlims_min,
    plot_channel_list,
    plot_cmap_list,
    plot_list,
    plot_scalebar_list,
    plot_title_list,
    same_area_switch,
):
    mo.stop(not plot_button.value)

    _plot_data = [0]*num_plots.value
    _plot_coords = [0]*num_plots.value
    _plot_colormaps = plot_cmap_list.value
    _plot_titles = plot_title_list.value
    _plot_cbarlabels = plot_cbarlabel_list.value
    _plot_scalebar_sizes = plot_scalebar_list.value
    _plot_clims = list(zip(lim_float(plot_cbarlims_min.value),lim_float(plot_cbarlims_max.value)))

    for _idx, _plot_file in enumerate(plot_list):
        if type(loaded_data[_plot_file.value]).__name__ == 'hs_data':
            _plot_coords[_idx] = loaded_data[_plot_file.value].coords
            _plot_data[_idx] = get_image(_plot_file.value,plot_channel_list[_idx][0].value,plot_channel_list[_idx][1].value)[0]
        else:
            _plot_data[_idx] = loaded_data[_plot_file.value].data[plot_channel_list[_idx].value]
            _plot_coords[_idx] = loaded_data[_plot_file.value].coords

    plot_fig = grid_plot(_plot_data,_plot_coords,cmaps=_plot_colormaps,colobarlabels=_plot_cbarlabels,titles=_plot_titles,scalebar_sizes=_plot_scalebar_sizes,same_area=same_area_switch.value,cbar_limits=_plot_clims)
    return (plot_fig,)


@app.cell
def _():
    # Plotting trpl curves section
    return


@app.cell
def _(loaded_data, mo, table_refresh):
    # trpl curve selection, labels and colors are made for every loaded curve so changing the selection doesnt clear them
    table_refresh

    trpl_names = [_name for _name in loaded_data if type(loaded_data[_name]).__name__ == 'trpl_data']
    trpl_color_list = ['tab:blue','tab:orange','tab:green','tab:red','tab:purple','tab:brown','tab:pink','tab:gray','tab:olive','tab:cyan','black']

    trpl_select = mo.ui.multiselect(trpl_names,label='TRPL curves',full_width=True)
    trpl_labels = mo.ui.dictionary({_name:mo.ui.text(value=_name.removesuffix('_OTCSPC.pqres'),placeholder='none',full_width=True) for _name in trpl_names})
    trpl_colors = mo.ui.dictionary({_name:mo.ui.dropdown(trpl_color_list,full_width=True,allow_select_none=False,value=trpl_color_list[_idx%len(trpl_color_list)]) for _idx,_name in enumerate(trpl_names)})
    return trpl_color_list, trpl_colors, trpl_labels, trpl_names, trpl_select


@app.cell
def _(mo):
    trpl_normalise = mo.ui.switch(label='Normalise',value=True)
    trpl_log = mo.ui.switch(label='Log scale',value=True)
    trpl_shift = mo.ui.switch(label='Peak at t = 0')
    trpl_xmin = mo.ui.text(placeholder='auto',full_width=True)
    trpl_xmax = mo.ui.text(placeholder='auto',full_width=True)
    trpl_plot_button = mo.ui.run_button(label='Plot TRPL')
    return (
        trpl_log,
        trpl_normalise,
        trpl_plot_button,
        trpl_shift,
        trpl_xmax,
        trpl_xmin,
    )


@app.cell
def _(mo):
    trpl_ymin = mo.ui.text(placeholder='auto',full_width=True)
    trpl_ymax = mo.ui.text(placeholder='auto',full_width=True)
    return trpl_ymax, trpl_ymin


@app.cell
def _(mo, trpl_names):
    # adding tcspc fits to loaded trpl curves
    trpl_fit_curve = mo.ui.dropdown(trpl_names,searchable=True,full_width=True)
    trpl_fit_button = mo.ui.run_button(label='Add fit')
    return trpl_fit_button, trpl_fit_curve


@app.cell
def _(Path, loaded_data, mo, trpl_fit_curve):
    # fit files from the same workspace as the curve, leaving out the automatic measurement results
    _fit_files = {}
    if trpl_fit_curve.value is not None:
        for _file in sorted(Path(loaded_data[trpl_fit_curve.value].file).parent.glob('*.pqres')):
            if not _file.name.endswith(('_OTCSPC.pqres','_OFLIM.pqres','_OTrace.pqres','_OFCS.pqres')):
                _fit_files[_file.name] = str(_file)

    trpl_fit_file = mo.ui.dropdown(_fit_files,searchable=True,full_width=True)
    return (trpl_fit_file,)


@app.cell
def _(
    add_tcspc_fit,
    loaded_data,
    mo,
    trpl_fit_button,
    trpl_fit_curve,
    trpl_fit_file,
):
    trpl_fit_message = mo.md('')

    if trpl_fit_button.value == True:
        if trpl_fit_curve.value is None or trpl_fit_file.value is None:
            trpl_fit_message = mo.callout(kind='warn',value='Select a TRPL curve and a fit file first')
        else:
            try:
                _channels = add_tcspc_fit(loaded_data[trpl_fit_curve.value],trpl_fit_file.value)
            except Exception as _error:
                trpl_fit_message = mo.callout(kind='danger',value='Could not add fit: '+str(_error))
            else:
                trpl_fit_message = mo.callout(kind='success',value='Added '+', '.join(_channels)+' to '+trpl_fit_curve.value)
    return (trpl_fit_message,)


@app.cell
def _(mo):
    trpl_show_fits = mo.ui.switch(label='Show fits',value=True)
    trpl_show_taus = mo.ui.switch(label='Lifetimes in legend',value=True)
    return trpl_show_fits, trpl_show_taus


@app.cell
def _(
    loaded_data,
    mo,
    np,
    plt,
    trpl_colors,
    trpl_labels,
    trpl_log,
    trpl_normalise,
    trpl_plot_button,
    trpl_select,
    trpl_shift,
    trpl_show_fits,
    trpl_show_taus,
    trpl_xmax,
    trpl_xmin,
    trpl_ymax,
    trpl_ymin,
):
    mo.stop(not trpl_plot_button.value)
    mo.stop(len(trpl_select.value) == 0)

    trpl_fig, _ax = plt.subplots(layout='tight')

    for _name in trpl_select.value:
        _time = loaded_data[_name].time
        _counts = loaded_data[_name].data['Counts']

        _fits = loaded_data[_name].fits if trpl_show_fits.value else {}
        _norm = np.max(_counts) if trpl_normalise.value else 1 # fits are scaled by the same factor as the data

        if trpl_shift.value == True:
            _time = _time-_time[np.argmax(_counts)]

        # data is drawn faintly when it has a fit on top
        _ax.plot(_time,_counts/_norm,color=trpl_colors[_name].value,linewidth=1,alpha=0.35 if _fits else 1,label=trpl_labels[_name].value)

        for _idx, (_channel,_taus) in enumerate(_fits.items()):
            _fit_label = trpl_labels[_name].value+' fit'
            if trpl_show_taus.value == True and len(_taus) > 0:
                _fit_label += '\n'+r'$\tau$ = '+', '.join(f'{_tau:.3g}' for _tau in _taus)+' ns'
            _ax.plot(_time,loaded_data[_name].data[_channel]/_norm,color=trpl_colors[_name].value,linewidth=1.5,linestyle=['-','--',':','-.'][_idx%4],label=_fit_label)

    if trpl_log.value == True:
        _ax.set_yscale('log')

    _ax.set_xlim(lim_float([trpl_xmin.value,trpl_xmax.value]))
    _ax.set_ylim(lim_float([trpl_ymin.value,trpl_ymax.value]))
    _ax.set_xlabel('Time (ns)')
    _ax.set_ylabel('Normalised counts' if trpl_normalise.value else 'Counts')
    _ax.legend()
    return (trpl_fig,)


@app.cell
def _():
    # Plotting time traces and real time scans section
    return


@app.cell
def _(mo):
    trace_num = mo.ui.number(label='Number of traces',start=1,step=1)
    trace_plot_button = mo.ui.run_button(label='Plot traces')
    return trace_num, trace_plot_button


@app.cell
def _(loaded_data, mo, table_refresh, trace_num):
    # every channel of the loaded time traces and real time scans
    table_refresh
    trace_options = {}
    for _name in loaded_data:
        if type(loaded_data[_name]).__name__ in ('tt_data','rts_data'):
            for _channel in loaded_data[_name].data:
                trace_options[_name+': '+_channel] = (_name,_channel)

    trace_select = mo.ui.array([mo.ui.dropdown(trace_options,searchable=True,full_width=True)]*trace_num.value)
    return (trace_select,)


@app.cell
def _(mo, trace_num, trpl_color_list):
    # kept apart from the channel select so changing channels or loading data doesnt clear them
    trace_labels = mo.ui.array([mo.ui.text(placeholder='channel name',full_width=True)]*trace_num.value)
    trace_titles = mo.ui.array([mo.ui.text(placeholder='none',full_width=True)]*trace_num.value)
    trace_colors = mo.ui.array([mo.ui.dropdown(trpl_color_list,full_width=True,allow_select_none=False,value=trpl_color_list[_idx%len(trpl_color_list)]) for _idx in range(trace_num.value)])
    trace_xmin = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*trace_num.value)
    trace_xmax = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*trace_num.value)
    trace_ymin = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*trace_num.value)
    trace_ymax = mo.ui.array([mo.ui.text(placeholder='auto',full_width=True)]*trace_num.value)
    return (
        trace_colors,
        trace_labels,
        trace_titles,
        trace_xmax,
        trace_xmin,
        trace_ymax,
        trace_ymin,
    )


@app.cell
def _(
    loaded_data,
    mo,
    plt,
    trace_colors,
    trace_labels,
    trace_num,
    trace_plot_button,
    trace_select,
    trace_titles,
    trace_xmax,
    trace_xmin,
    trace_ymax,
    trace_ymin,
):
    mo.stop(not trace_plot_button.value)

    _rows = [_idx for _idx in range(trace_num.value) if trace_select.value[_idx] is not None] # skip rows without a channel
    mo.stop(len(_rows) == 0)

    trace_fig, _axes = plt.subplots(len(_rows),1,layout='tight',squeeze=False,figsize=(8,1.5+2.5*len(_rows)))

    for _ax, _idx in zip(_axes[:,0],_rows):
        _name, _channel = trace_select.value[_idx]
        _data = loaded_data[_name]

        _ax.plot(_data.time,_data.data[_channel],color=trace_colors.value[_idx],linewidth=1)
        _ax.set_xlim(lim_float([trace_xmin.value[_idx],trace_xmax.value[_idx]]))
        _ax.set_ylim(lim_float([trace_ymin.value[_idx],trace_ymax.value[_idx]]))
        _ax.set_xlabel('Time (s)')
        _ax.set_ylabel(trace_labels.value[_idx] or f'{_channel} ({_data.units[_channel]})') # channel name if no label is given
        _ax.set_title(trace_titles.value[_idx])
    return (trace_fig,)


@app.cell
def _():
    # Plotting histograms section
    return


@app.cell
def _(mo):
    hist_num = mo.ui.number(label='Number of histograms',start=1,step=1)
    hist_bins = mo.ui.number(start=1,step=1,value=500,full_width=True)
    hist_xlabel = mo.ui.text(placeholder='channel name',full_width=True)
    hist_xmin = mo.ui.text(placeholder='auto',full_width=True)
    hist_xmax = mo.ui.text(placeholder='auto',full_width=True)
    hist_ymin = mo.ui.text(placeholder='auto',full_width=True)
    hist_ymax = mo.ui.text(placeholder='auto',full_width=True)
    hist_plot_button = mo.ui.run_button(label='Plot histograms')
    return (
        hist_bins,
        hist_num,
        hist_plot_button,
        hist_xlabel,
        hist_xmax,
        hist_xmin,
        hist_ymax,
        hist_ymin,
    )


@app.cell
def _():
    hist_picked = {'file':{},'channel':{}} # remembers what is selected in each row, so the dropdowns arent cleared when they are remade
    return (hist_picked,)


@app.cell
def _(hist_num, hist_picked, loaded_data, mo, table_refresh):
    # files that can be used for histograms, everything except trpl curves
    table_refresh
    _files = [_name for _name in loaded_data if type(loaded_data[_name]).__name__ != 'trpl_data']

    def _file_dropdown(row):
        picked = hist_picked['file'].get(row)
        return mo.ui.dropdown(_files,value=picked if picked in _files else None,searchable=True,full_width=True,on_change=lambda value: hist_picked['file'].update({row:value}))

    hist_files = mo.ui.array([_file_dropdown(_idx) for _idx in range(hist_num.value)])
    return (hist_files,)


@app.cell
def _(channel_refresh, hist_files, hist_picked, loaded_data, mo):
    # channels of the selected files
    channel_refresh

    def _channel_dropdown(row,name):
        channels = list(loaded_data[name].data) if name in loaded_data else []
        picked = hist_picked['channel'].get(row)
        return mo.ui.dropdown(channels,value=picked if picked in channels else None,searchable=True,full_width=True,on_change=lambda value: hist_picked['channel'].update({row:value}))

    hist_channels = mo.ui.array([_channel_dropdown(_idx,_name) for _idx,_name in enumerate(hist_files.value)])
    return (hist_channels,)


@app.cell
def _(hist_num, mo, trpl_color_list):
    # kept apart from the channel select so changing channels or loading data doesnt clear them
    hist_labels = mo.ui.array([mo.ui.text(placeholder='file name',full_width=True)]*hist_num.value)
    hist_colors = mo.ui.array([mo.ui.dropdown(trpl_color_list,full_width=True,allow_select_none=False,value=trpl_color_list[_idx%len(trpl_color_list)]) for _idx in range(hist_num.value)])
    return hist_colors, hist_labels


@app.cell
def _(
    hist_bins,
    hist_channels,
    hist_colors,
    hist_files,
    hist_labels,
    hist_num,
    hist_plot_button,
    hist_xlabel,
    hist_xmax,
    hist_xmin,
    hist_ymax,
    hist_ymin,
    loaded_data,
    mo,
    np,
    plt,
):
    mo.stop(not hist_plot_button.value)

    _rows = [_idx for _idx in range(hist_num.value) if hist_channels.value[_idx] is not None] # skip rows without a channel
    mo.stop(len(_rows) == 0)

    _values = {}
    for _idx in _rows:
        _flat = np.array(loaded_data[hist_files.value[_idx]].data[hist_channels.value[_idx]],dtype=float).flatten()
        _values[_idx] = _flat[np.isfinite(_flat)]

    # same bins for every histogram so the heights can be compared, spread over the x limits if they are given
    _xmin, _xmax = lim_float([hist_xmin.value,hist_xmax.value])
    _bin_min = min(np.min(_v) for _v in _values.values()) if _xmin is None else _xmin
    _bin_max = max(np.max(_v) for _v in _values.values()) if _xmax is None else _xmax
    _bins = np.histogram_bin_edges([],bins=hist_bins.value,range=(_bin_min,_bin_max))

    hist_fig, _ax = plt.subplots(layout='tight')

    for _idx in _rows:
        _color = hist_colors.value[_idx]
        # see through fill with a solid outline
        _ax.hist(_values[_idx],bins=_bins,histtype='stepfilled',facecolor=(_color,0.5),edgecolor=_color,label=hist_labels.value[_idx] or hist_files.value[_idx])

    _channels = list(dict.fromkeys(hist_channels.value[_idx] for _idx in _rows))
    _ax.set_xlim(_xmin,_xmax)
    _ax.set_ylim(lim_float([hist_ymin.value,hist_ymax.value]))
    _ax.set_xlabel(hist_xlabel.value or ', '.join(_channels))
    _ax.set_ylabel('Count')
    _ax.legend()
    return (hist_fig,)


@app.function
def lim_float(lims):
    new_lims = []
    for lim in lims:
        if lim == '':
            new_lims.append(None)
        else:
            new_lims.append(float(lim))
    return new_lims


@app.cell
def _(mo):
    def control_grid(headers,rows,widths):
        """lines up ui elements in a table, so every column has one label at the top
        parameters:
        - headers (list of str): label for each column
        - rows (list of lists): ui elements (or text) in each row
        - widths (list of str): css width of each column, e.g. '100px' or 'minmax(150px,2fr)'
        """
        cells = ['<div style="font-size:0.8rem;font-weight:600;opacity:0.7">'+header+'</div>' for header in headers]
        cells += ['<div style="min-width:0">'+mo.as_html(item).text+'</div>' for row in rows for item in row]
        return mo.Html('<div style="overflow-x:auto;padding:2px"><div style="display:grid;gap:6px 10px;align-items:center;grid-template-columns:'+' '.join(widths)+'">'+''.join(cells)+'</div></div>')

    return (control_grid,)


@app.cell
def _(loaded_data):
    def image_data_names():
        """names of loaded data that can be plotted as images, i.e. everything except trpl curves, time traces and real time scans"""
        return [_name for _name in loaded_data if type(loaded_data[_name]).__name__ not in ('trpl_data','tt_data','rts_data')]

    return (image_data_names,)


@app.cell
def _(loaded_data, np):
    def image_channels(name):
        """channels that can be selected for a loaded image, hs data can also be used at a single wavelength"""
        if name is None:
            return []
        channels = list(loaded_data[name].data)
        if type(loaded_data[name]).__name__ == 'hs_data':
            channels.append('Wavelength')
        return channels

    def get_image(name,channel,wvl=None):
        """returns the image (as floats so that counts can go negative and arent rounded) and its channel name"""
        if type(loaded_data[name]).__name__ == 'hs_data' and channel == 'Wavelength':
            image, measured_wvl = loaded_data[name].wavelength_image(wvl)
            return np.array(image,dtype=float), f'{measured_wvl:g} nm'
        return np.array(loaded_data[name].data[channel],dtype=float), channel

    return get_image, image_channels


@app.function
def file_ext(filename):
    rev = filename[::-1]
    rev_cut = rev[:rev.find('.')]
    return rev_cut[::-1]


@app.cell
def _(np, plt, same_area_function):
    #grid plotting function
    def grid_plot(data,coords,colobarlabels=None,cmaps=None,scalebar_sizes=25,scalebar_color='k',titles=None,cbar_ticks=None,cbar_limits=None,same_area=False):
        """ Plots arbitrary number of images in a grid in order of the data given.
        parameters:
        - data (array of 2d data sets): list of data to plot
        - coords (array of tuples (x,y)): coordinates to plot each data set in um
        - colorbarlabels {optional} (array of str): label for each colobar
        - cmaps {optional} (array of valid colormaps): colormap for each image
        - scalebar_sizes {optional} (array of int or float): size for each scalebar
        - scalebar_color {optional} (str, valid color): color for the scalebars
        - titles {optional} (array of str): title for each subplot
        - cbar_ticks {optional} (array of 1d arrays): colobar tick array for each colorbar
        - cbar_limits {optional} (array of tuples (min,max)): min and max value for each colorbar
        - same_area {optional} (bool): option to crop images to same area as smallest image
        """
        num_images = len(data)
        nrows = round(num_images/2+0.1)

        if num_images == 1:
            figsize = (6,5) #half width for only 1 image
            ncols =1
        else:
            figsize = (12,5*nrows)
            ncols = 2

        if colobarlabels == None:
            colobarlabels = ['']*num_images

        if type(scalebar_sizes)==int or len(scalebar_sizes) == 1:
            scalebar_sizes = np.ones(num_images,dtype=int)*scalebar_sizes

        if cmaps == None:
            cmaps = ['viridis']*num_images

        if titles == None:
            titles = ['']*num_images

        if cbar_ticks == None:
            cbar_ticks = [None]*num_images

        if cbar_limits == None:
            cbar_limits = []
            for data_i in data:
                cbar_limits.append((np.nanmin(data_i),np.nanmax(data_i)))
        if same_area == True:
            [xlims,ylims] = same_area_function(coords)

        fig, empty_ax = plt.subplots(figsize=figsize,layout='constrained')
        fig.clear()

        for i in range(num_images):
            X,Y = np.meshgrid(coords[i][0],coords[i][1])
            ax = fig.add_subplot(nrows,ncols,i+1,aspect=1)
            im = ax.pcolormesh(coords[i][1],coords[i][0],data[i],cmap=cmaps[i],vmin=cbar_limits[i][0],vmax=cbar_limits[i][1],shading='auto')
            ax.set_xticks([])
            ax.set_yticks([])
            if same_area == True:
                ax.set_xlim(xlims[i])
                ax.set_ylim(ylims[i])
            xmin,xmax = ax.get_xlim()
            ymin,ymax = ax.get_ylim()
            if not scalebar_sizes[i] == 0:
                scalebar = ax.add_patch(plt.Rectangle((xmin+0.05*(xmax-xmin),ymin+0.05*(ymax-ymin)),width=scalebar_sizes[i],height=0.025*(ymax-ymin),color=scalebar_color))
                ax.text(scalebar.get_x(),scalebar.get_y()+scalebar.get_height()*1.3,f'{scalebar_sizes[i]}um',weight=700,color=scalebar_color)
            fig.colorbar(im,label=colobarlabels[i],pad=0,ax=ax,ticks=cbar_ticks[i])
            ax.set_title(titles[i])
        fig.get_layout_engine().set(h_pad=0.2)
        #plt.show()

        return fig

    return (grid_plot,)


@app.cell
def _(np):
    def same_area_function(coords):
        x_lengths = []
        y_lengths = []
        for i in coords:
            x_lengths.append(np.max(i[0])-np.min(i[0]))
            y_lengths.append(np.max(i[1])-np.min(i[1]))
        areas = np.multiply(x_lengths,y_lengths)
        smallest = np.argmin(areas)

        x_lims = []
        y_lims = []
        for indx,k in enumerate(coords):
            if indx == smallest:
                x_lims.append([np.min(k[0]),np.max(k[0])])
                y_lims.append([np.min(k[1]),np.max(k[1])])
            else:
                mid_x = np.max(k[0])/2
                mid_y = np.max(k[1])/2

                x_min = mid_x - x_lengths[smallest]/2
                x_max = mid_x + x_lengths[smallest]/2

                y_min = mid_y - y_lengths[smallest]/2
                y_max = mid_y + y_lengths[smallest]/2

                x_lims.append([x_min,x_max])
                y_lims.append([y_min,y_max])

        return [x_lims,y_lims]

    return (same_area_function,)


@app.cell
def _(
    load_pqres_file,
    load_ptu_file,
    loaded_data,
    pq_file_dropdown,
    pq_filepath,
    pq_load,
    pq_ws_dropdown,
    set_table_refresh,
):
    # Open and proccess lifetime data (ptu file)
    # would be nice if we could open the analysed pqres file :( WE CAN!

    if pq_load.value == True:
        pq_workspace = pq_ws_dropdown.value+'/'
        pq_filename = pq_file_dropdown.value

        if file_ext(pq_filename) == 'ptu': # check if its a .ptu file
            loaded_data[pq_filename] = load_ptu_file(pq_filepath+pq_workspace+pq_filename)

        elif file_ext(pq_filename) == 'pqres': # or check if its pqres file
            loaded_data[pq_filename] = load_pqres_file(pq_filepath+pq_workspace+pq_filename)

        else:
            print('Not a .ptu or .pqres file')

        set_table_refresh(True)
    return


@app.cell
def _(np, ptu):
    def load_ptu_file(file):
        """loads ptu file int, calculates fast lifetime, and flips ud"""

        pq_data_temp = ptu.PtuFile(file)
        pq_data_array = pq_data_temp[0,:,:,0,:]

        pq_intensity = pq_data_temp[0,:,:,0,::-1]
        lt_hist = pq_data_temp.decode_histogram()[0,:]
        time_array = np.array(range(len(lt_hist)))*pq_data_temp.tcspc_resolution # pixels * resolution for time axis
        t0 = time_array[np.argwhere(lt_hist[:np.argmax(lt_hist)]<np.max(lt_hist)*0.2)][-1][0] # finding the rising edge of the decay curve (t0) by taking latest time where counts < 20% of peak count 

        nx = len(pq_data_array[:,0,0])
        ny = len(pq_data_array[0,:,0])
        pq_lifetime = np.zeros([nx,ny])

        for px in range(nx):
            for py in range(ny):
                _pixel = pq_data_array[px,py,:]
                try:
                    fasttau = np.average(time_array,weights=_pixel) # calculating average photon arrival time
                except:
                    fasttau = t0 #if average doesnt work, i.e. weights = 0, just sets the lifetime to 0

                pq_lifetime[px,py] = fasttau-t0 # offsetting by 't0'

        #extracting coords, center is (0,0)
        pq_x = pq_data_temp.coords['X']*1e6
        pq_y = pq_data_temp.coords['Y']*1e6

        pq_intensity_ud = np.flipud(pq_intensity)
        pq_lifetime_ud = np.flipud(pq_lifetime)

        return pq_data(pq_intensity_ud,pq_lifetime_ud*1e9,[pq_x,pq_y])

    return (load_ptu_file,)


@app.cell
def _(load_trpl_file, load_tt_file, np, ptu):
    def load_pqres_file(file):
        """loads pqres file int and lifetime, and flips ud. OTCSPC files are loaded as trpl curves and OTrace files as time traces instead"""
        if str(file).endswith('OTCSPC.pqres'):
            return load_trpl_file(file)
        if str(file).endswith('OTrace.pqres'):
            return load_tt_file(file)

        pq_data_temp = ptu.PqFile(file)
        pq_data_array = pq_data_temp.tags
        nx = pq_data_array['VarAnaFLTPixX']
        ny = pq_data_array['VarAnaFLTPixY']
        pq_lt_temp = np.array(pq_data_array['VarAnaFLTData'])
        pq_int_temp = np.array(pq_data_array['VarAnaIntData'])

        if np.shape(pq_lt_temp)[0] < nx*ny:
            # if the data has missing elements shorter than the resolution squared im adding nans, so pixels that werent measured stay empty
            pq_missing = np.full(nx*ny-np.shape(pq_lt_temp)[0],np.nan)
            pq_lifetime = np.append(pq_lt_temp,pq_missing).reshape(nx,ny)*1e9 #ns
            pq_intensity = np.append(pq_int_temp,pq_missing).reshape(nx,ny)

        else:
            pq_lifetime = pq_lt_temp.reshape(nx,ny)*1e9 #ns
            pq_intensity = pq_int_temp.reshape(nx,ny)

        # building x and y coords, center is (0,0)
        pq_x = np.linspace(pq_data_array['VarAnaFLTOffX'],nx*pq_data_array['VarImageResolution'],nx) #um
        pq_y = np.linspace(pq_data_array['VarAnaFLTOffY'],ny*pq_data_array['VarImageResolution'],ny) #um

        pq_intensity_ud = np.flipud(pq_intensity)
        pq_lifetime_ud = np.flipud(pq_lifetime)

        return pq_data(pq_intensity_ud,pq_lifetime_ud,[pq_x,pq_y])


    return (load_pqres_file,)


@app.cell
def _(np, ptu):
    def load_trpl_file(file):
        """loads the overall decay curve from a OTCSPC.pqres file"""
        trpl_tags = ptu.PqFile(file).tags
        trpl_time = np.array(trpl_tags['VarOverallDecayX'])*1e9 #ns
        trpl_counts = np.array(trpl_tags['VarOverallDecayY'])

        return trpl_data(trpl_time,trpl_counts,str(file))

    return (load_trpl_file,)


@app.cell
def _(np, ptu):
    def load_tt_file(file):
        """loads the intensity time trace from a OTrace.pqres file"""
        tt_tags = ptu.PqFile(file).tags
        tt_counts = np.array(tt_tags['VarTimeTrace_0Data'])
        tt_bin_width = tt_tags['VarTimeTrace_0BinW']*1e-6 # us to s

        tt = tt_data(np.arange(len(tt_counts))*tt_bin_width,tt_bin_width)
        tt.add_data('Counts',tt_counts,'counts') # counts in each time bin
        tt.add_data('Count rate',tt_counts/tt_bin_width,'counts/s')
        return tt

    return (load_tt_file,)


@app.cell
def _(Path, np, ptu):
    def add_tcspc_fit(curve,file):
        """adds the fits in a TCSPC fitting .pqres file to a trpl_data curve as new channels, returns the channel names.
        raises a ValueError if the file has no fit, or if the fit was made on a different decay"""
        fit_tags = ptu.PqFile(file).tags
        fit_name = Path(file).stem
        counts = curve.data['Counts']

        # each fit is saved as a numbered list of names (VarTF_0_N55 = 'y_FittedCurve') and values (VarTF_0_V55Y)
        fit_keys = {}
        for tag, value in fit_tags.items():
            if tag.startswith('VarTF_') and tag.count('_') == 2 and isinstance(value,str):
                fit_number, item = tag.split('_')[1:]
                if item[0] == 'N':
                    fit_keys.setdefault(fit_number,{})[value] = 'VarTF_'+fit_number+'_V'+item[1:]

        fits = []
        for keys in fit_keys.values():
            if 'y_FittedCurve' in keys and keys['y_FittedCurve']+'Y' in fit_tags:
                fit_curve = np.array(fit_tags[keys['y_FittedCurve']+'Y'],dtype=float)
                fit_raw = np.array(fit_tags[keys['y_RawData']+'Y'])
                taus = np.atleast_1d(fit_tags[keys['tau']])*1e9 if 'tau' in keys else [] #ns
                fits.append((fit_curve,fit_raw,taus))

        if len(fits) == 0:
            raise ValueError(fit_name+' is not a TCSPC fit file')

        channels = []
        for idx, (fit_curve,fit_raw,taus) in enumerate(fits):
            n = min(len(fit_raw),len(counts))
            # the fit file contains the decay it was fitted to, so check it is this one
            if not np.array_equal(fit_raw[:n],counts[:n]):
                continue
            fit_full = np.full(len(counts),np.nan) # nan outside of the fitted range
            fit_full[:n] = fit_curve[:n]
            channel = fit_name if len(fits) == 1 else fit_name+' ('+str(idx+1)+')'
            curve.add_fit(channel,fit_full,[float(tau) for tau in taus])
            channels.append(channel)

        if len(channels) == 0:
            raise ValueError(fit_name+' was fitted to a different decay: '+str(fit_tags.get('VarDecayNames_0','unknown')))

        return channels

    return (add_tcspc_fit,)


@app.cell
def _():
    # HS loading and analysis
    return


@app.cell
def _(
    hs_file_dropdown,
    hs_filepath,
    hs_load,
    hs_usr_dropdown,
    hs_ws_dropdown,
    load_hs_file,
    loaded_data,
    set_table_refresh,
):
    # open hs and analyse file
    if hs_load.value == True:
        hs_usr = hs_usr_dropdown.value+'/'
        hs_workspace = hs_ws_dropdown.value+'/'
        hs_filename = hs_file_dropdown.value


        loaded_data[hs_filename] = load_hs_file(hs_filepath+hs_usr+hs_workspace+hs_filename)


        set_table_refresh(True)
    return


@app.cell
def _(h5py, hs_data, np):
    def load_hs_file(file):
        hs_data_temp = h5py.File(file)
        hs_data_array = np.array(hs_data_temp['Cube']['Images'])
        hs_wavelength_array = np.array(hs_data_temp['Cube']['Wavelength'])

        hs_mag = int(hs_data_temp['Cube']['Info']['Optics'].attrs['Objective'][0].replace('x',''))
        roisize = hs_data_temp['Cube']['Info']['Camera'].attrs['RoiSize']
        roistart = hs_data_temp['Cube']['Info']['Camera'].attrs['RoiStart']
        hs_res = (hs_data_temp['Cube']['Info']['Camera'].attrs['PixelSizeNm'][0]/hs_mag)*1e-3 #um
        hs_size = np.shape(hs_data_array)
        hs_x = np.arange(roistart[0]*hs_res,(roistart[0]+roisize[0])*hs_res,hs_res)
        hs_y = np.arange(roistart[1]*hs_res,(roistart[1]+roisize[1])*hs_res,hs_res)

        return hs_data(hs_data_array,[hs_x,hs_y],hs_wavelength_array)    

    return (load_hs_file,)


@app.cell
def _(np):
    def hs_peak_position_basic(data_array,wvl_array):
        len_z,len_x,len_y = np.shape(data_array)
        peak_pos_array = []

        for ix in range(len_x):
            for iy in range(len_y):
                spec = data_array[:,ix,iy]
                peak_pos_array.append(wvl_array[np.argmax(spec)])

        return np.flipud(np.reshape(peak_pos_array,[len_x,len_y]))


    return (hs_peak_position_basic,)


@app.cell
def _():
    # JPK loading and analysis
    return


@app.cell
def _(
    jpk_file_dropdown,
    jpk_filepath,
    jpk_load,
    jpk_ws_dropdown,
    load_gwy_file,
    load_jpk_file,
    load_rts_file,
    loaded_data,
    set_table_refresh,
):
    # loading jpk data button

    if jpk_load.value == True:
        jpk_workspace = jpk_ws_dropdown.value+'/'
        jpk_filename = jpk_file_dropdown.value

        if file_ext(jpk_filename) == 'jpk':
            loaded_data[jpk_filename] = load_jpk_file(jpk_filepath+jpk_workspace+jpk_filename)

        if file_ext(jpk_filename) == 'jpk-qi-image':
            loaded_data[jpk_filename] = load_jpk_file(jpk_filepath+jpk_workspace+jpk_filename)

        if file_ext(jpk_filename) == 'gwy':
            loaded_data[jpk_filename] = load_gwy_file(jpk_filepath+jpk_workspace+jpk_filename)

        if file_ext(jpk_filename) == 'out':
            loaded_data[jpk_filename] = load_rts_file(jpk_filepath+jpk_workspace+jpk_filename)

        set_table_refresh(True)
    return


@app.cell
def _(jpk_channels, load_jpk, np):
    #loading .jpk data function
    # to do: add offsets from jpk metadata incase the image wasnt centered

    def load_jpk_file(file):

        jpk_channel_list = jpk_channels(file)
        jpk_im_temp, jpk_res = load_jpk(file, channel=jpk_channel_list[0])
        jpk_res = np.abs(jpk_res)*1e-3 #um
        jpk_x = np.linspace(0,np.shape(jpk_im_temp)[0]*jpk_res,np.shape(jpk_im_temp)[0])
        jpk_y = np.linspace(0,np.shape(jpk_im_temp)[1]*jpk_res,np.shape(jpk_im_temp)[1])

        jpk_data_temp = jpk_data(channels=jpk_channel_list,coords=[jpk_x,jpk_y])

        for channel in jpk_channel_list:
            jpk_im, jpk_res = load_jpk(file, channel=channel)
            jpk_data_temp.add_data(channel,np.flipud(jpk_im))
        return jpk_data_temp

    return (load_jpk_file,)


@app.cell
def _(tifffile):
    def jpk_channels(file):

        tif = tifffile.TiffFile(file)
        channel_list = []
        jpk_tags = {'n_slots': 32896,
      'default_slot': 32897,
      'first_slot_tag': 32912,
      'first_scaling_type': 32931,
      'first_scaling_name': 32932,
      'first_offset_name': 32933,
      'channel_name': 32848,
      'trace_retrace': 32849,
      'grid_ulength': 32834,
      'grid_vlength': 32835,
      'grid_ilength': 32838,
      'grid_jlength': 32839,
      'slot_size': 48,}

        for i, page in enumerate(tif.pages[1:]):  # [0] is thumbnail
            available_channel = page.tags[jpk_tags["channel_name"]].value  # keys are hexadecimal values
            if page.tags[jpk_tags["trace_retrace"]].value == 0:  # whether img is trace or retrace
                tr_rt = "trace"
            else:
                tr_rt = "retrace"
            channel_list.append(f"{available_channel}_{tr_rt}")

        return channel_list

    return (jpk_channels,)


@app.cell
def _(Any, gwy, np):
    #loading from gwy, needs testing
    def load_gwy_file(file):

        #stuff from afm reader source code to get channels
        from pathlib import Path
        file_path = Path(file)
        filename = file_path.stem

        image_data_dict: dict[Any, Any] = {}
        with Path.open(file_path, "rb") as open_file:  # pylint: disable=unspecified-encoding
                # Read header
                header = open_file.read(4)
                #logger.debug(f"Gwy file header: {header.decode}")

                gwy.gwy_read_object(open_file, data_dict=image_data_dict)

        jpk_channel_list = list(gwy.gwy_get_channels(gwy_file_structure=image_data_dict).keys())

        #normal stuff

        jpk_im_temp, jpk_res = gwy.load_gwy(file,channel=jpk_channel_list[0])
        jpk_res = jpk_res*1e-3 #um
        jpk_x = np.arange(0,np.shape(jpk_im_temp)[0]*jpk_res,jpk_res)
        jpk_y = np.arange(0,np.shape(jpk_im_temp)[1]*jpk_res,jpk_res)
        jpk_data_temp = jpk_data(channels=jpk_channel_list,coords=[jpk_x,jpk_y])

        for channel in jpk_channel_list:
            jpk_im, jpk_res = gwy.load_gwy(file,channel=channel)
            jpk_data_temp.add_data(channel,jpk_im)
        return jpk_data_temp


    return (load_gwy_file,)


@app.cell
def _(pd):
    def load_rts_file(file):
        """loads a real time scan .out file, channel names and units are read from the header"""
        header = {}
        with open(file,encoding='utf-8') as rts_file:
            for line in rts_file:
                if not line.startswith('#'):
                    break
                key, _, value = line[1:].partition(':')
                header[key.strip()] = value.strip()

        names = header['fancyNames'].strip('"').split('" "') # each name is in quotes as they can contain spaces
        units = header['units'].split()
        table = pd.read_csv(file,comment='#',sep=' ',skipinitialspace=True,names=names)

        # first column is always the time
        rts = rts_data(table[names[0]].to_numpy(),float(header['sampleFrequency']))
        for name, unit in zip(names[1:],units[1:]):
            rts.add_data(name,table[name].to_numpy(),unit)
        return rts

    return (load_rts_file,)


@app.cell
def _():
    #analysis functions, remove tilt and median flatten taken from https://github.com/AFM-SPM/TopoStats
    return


@app.cell
def _(np, npt):
    def remove_tilt(image: npt.NDArray, mask: npt.NDArray = None) -> npt.NDArray:
        """
        Remove the planar tilt from an image (linear in 2D spaces).

        Uses a linear fit of the medians of the rows and columns to determine the linear slants in x and y directions
        and then subtracts the fit from the columns.

        Parameters
        ----------
        image : npt.NDArray
            2-D image of the data to remove the planar tilt from.
        mask : npt.NDArray
            Boolean array of points to mask (ignore).

        Returns
        -------
        npt.NDArray
            Numpy array of image with tilt removed.
        """
        image = image.copy()
        if mask is not None:
            read_matrix = np.ma.masked_array(image, mask=mask, fill_value=np.nan).filled()
        else:
            read_matrix = image

        # Line of best fit
        # Calculate medians
        medians_x = [np.nanmedian(read_matrix[:, i]) for i in range(read_matrix.shape[1])]
        medians_y = [np.nanmedian(read_matrix[j, :]) for j in range(read_matrix.shape[0])]


        # Fit linear x
        px = np.polyfit(range(0, len(medians_x)), medians_x, 1)
        py = np.polyfit(range(0, len(medians_y)), medians_y, 1)

        if px[0] != 0:
            if not np.isnan(px[0]):
                for row in range(0, image.shape[0]):
                    for col in range(0, image.shape[1]):
                        image[row, col] -= px[0] * (col)


        if py[0] != 0:
            if not np.isnan(py[0]):
                for row in range(0, image.shape[0]):
                    for col in range(0, image.shape[1]):
                        image[row, col] -= py[0] * (row)

        return image

    return (remove_tilt,)


@app.cell
def _(np):
    def floor(image):
        floored = image-np.min(image)
        return floored

    return (floor,)


@app.cell
def _(np):

    def median_flatten(
            image: np.typing.NDArray, mask: np.typing.NDArray = None, row_alignment_quantile: float = 0.5
        ) -> np.typing.NDArray:
        """
        Flatten images using median differences.

        Flatten the rows of an image, aligning the rows and centering the median around zero. When used with a mask,
        this has the effect of centering the background data on zero.

        Note this function does not handle scars.

        Parameters
        ----------
        image : npt.NDArray
            2-D image of the data to align the rows of.
        mask : npt.NDArray
            Boolean array of points to mask (ignore).
        row_alignment_quantile : float
            Quantile (in the range 0.0 to 1.0) used for defining the average background.

        Returns
        -------
        npt.NDArray
            Copy of the input image with rows aligned.
        """
        image = image.copy()
        if mask is not None:
            read_matrix = np.ma.masked_array(image, mask=mask, fill_value=np.nan).filled()
        else:
            read_matrix = image

        for row in range(image.shape[0]):
            # Get the median of the row
            m = np.nanquantile(read_matrix[row, :], row_alignment_quantile)
            if not np.isnan(m):
                image[row, :] -= m



        return image

    return (median_flatten,)


@app.cell
def _():
    # initialise classes
    return


@app.class_definition
class jpk_data:
    def __init__(self,coords,channels):
        self.data = {}
        self.coords = coords
        self.channels = channels

    def add_data(self,channel,im):
        self.data[channel] = im

    def add_channel(self,channel):
        self.channels.append(channel)


@app.class_definition
class rts_data:
    """real time scan (.out file), time in s. No image or coords, so it is kept out of the image dropdowns"""
    def __init__(self,time,sample_frequency):
        self.time = time
        self.sample_frequency = sample_frequency #Hz
        self.data = {}
        self.units = {} # channel name : unit

    def add_data(self,channel,values,unit=''):
        self.data[channel] = values
        self.units[channel] = unit


@app.class_definition
class pq_data:
    def __init__(self,int_im,lt_im,coords):
        self.data = {'Intensity':int_im,'Fast Lifetime':lt_im}
        self.coords = coords

    def add_data(self,channel,im):
        self.data[channel] = im


@app.class_definition
class trpl_data:
    """trpl decay curve, time in ns. No image or coords, so it is kept out of the image dropdowns"""
    def __init__(self,time,counts,file):
        self.time = time
        self.data = {'Counts':counts}
        self.file = file # full path, used to find fits in the same workspace
        self.fits = {} # fit channel name : list of lifetimes in ns

    def add_data(self,channel,curve):
        self.data[channel] = curve

    def add_fit(self,channel,curve,taus):
        self.add_data(channel,curve)
        self.fits[channel] = taus


@app.class_definition
class tt_data:
    """intensity time trace, time in s. No image or coords, so it is kept out of the image dropdowns"""
    def __init__(self,time,bin_width):
        self.time = time
        self.bin_width = bin_width #s
        self.data = {}
        self.units = {} # channel name : unit

    def add_data(self,channel,values,unit=''):
        self.data[channel] = values
        self.units[channel] = unit


@app.cell
def _(hs_peak_position_basic, np):
    class hs_data:
        def __init__(self,cube,coords,wvls):
            self.cube = cube # full spectral data [wavelength,x,y]
            self.coords = coords
            self.wvls = wvls
            self.mpm = hs_peak_position_basic(cube,wvls)
            self.data = {'Peak position':self.mpm} # image channels, same as the other classes

        def add_data(self,channel,im):
            self.data[channel] = im

        def wavelength_image(self,wvl):
            """image at the closest measured wavelength, returns the image and that wavelength"""
            idx = np.argmin(np.abs(self.wvls-wvl))
            if np.abs(self.wvls[idx]-wvl) > np.max(np.abs(np.diff(self.wvls))):
                raise ValueError(f'{wvl:g} nm is outside of the measured range ({np.min(self.wvls):g} - {np.max(self.wvls):g} nm)')
            return np.flipud(self.cube[idx]), self.wvls[idx]

    return (hs_data,)


@app.cell
def _(loaded_data, mo, np, plt):
    # histograms
    mo.stop(True)
    s6_cpd = loaded_data["ex_map_0V_1_OFLIM.pqres"].data["Fast Lifetime"]
    s23_cpd = loaded_data["ex_map_3V_1_OFLIM.pqres"].data["Fast Lifetime"]
    s20_cpd = loaded_data["ex_map_-3V_1_OFLIM.pqres"].data["Fast Lifetime"]

    s6_hist  = np.array(s6_cpd).flatten()
    s23_hist  = np.array(s23_cpd).flatten()
    s20_hist  = np.array(s20_cpd).flatten()

    plt.figure()
    plt.hist(s6_hist,bins=2000,color='r',label='0V Bias',histtype="step")
    plt.hist(s23_hist,bins=2000,color='b',label='+3V Bias',histtype="step")
    plt.hist(s20_hist,bins=2000,color='g',label='-3V Bias',histtype="step")
    plt.hist(s6_hist,bins=2000,color='r',alpha=0.5)
    plt.hist(s23_hist,bins=2000,color='b',alpha=0.5)
    plt.hist(s20_hist,bins=2000,color='g',alpha=0.5)
    plt.xlim(5,25)
    plt.legend()
    plt.xlabel('Fast Lifetime (ns)')
    plt.ylabel('Count')
    #plt.title("KPFM Distributions")
    plt.show()
    return


@app.cell(disabled=True)
def _(loaded_data, np, pl800, plt):
    #plot 3d
    # using either light source and shading or normalised colormap of data
    import matplotlib.colors as clr

    jpk_image = loaded_data['fapi_test_2.gwy'].data['Height']
    jpk_x, jpk_y = loaded_data['fapi_test_2.gwy'].coords
    plt.ion()

    fig3d, ax3d = plt.subplots(subplot_kw=dict(projection='3d'),figsize=(12,6))
    X_3d , Y_3d = np.meshgrid(jpk_x,jpk_y)

    _cmap = 'coolwarm'
    _cmaplabel = 'Lifetime (ns)'

    ls = clr.LightSource(270, 0)
    rgb = ls.shade(pl800, cmap=plt.get_cmap(_cmap), vert_exag=1, blend_mode='soft')#,vmin=-2.5,vmax=2.5)

    scamap = plt.cm.ScalarMappable(cmap=_cmap)
    #scamap.set_clim(vmin=-2.5,vmax=2.5)
    fcolors = scamap.to_rgba(pl800)

    surf = ax3d.plot_surface(X_3d,Y_3d,jpk_image,cmap=_cmap,facecolors=fcolors,rcount=np.shape(jpk_image)[0],ccount=np.shape(jpk_image)[1])
    cbar = fig3d.colorbar(scamap,ax=ax3d,shrink=0.3,pad=0.04,label=_cmaplabel)

    ax3d.set_box_aspect((1,1,0.2))

    ax3d.set_xlabel(str(round(np.max(jpk_x)-np.min(jpk_x)))+'um',labelpad=-10)
    ax3d.set_xticks([np.min(jpk_x),np.max(jpk_x)],labels=[])
    ax3d.tick_params(axis='x',pad=0)
    ax3d.set_ylabel(str(round(np.max(jpk_y)-np.min(jpk_y)))+'um',labelpad=-10)
    ax3d.set_yticks([np.min(jpk_y),np.max(jpk_y)],labels=[])

    ax3d.set_zlabel(str(round(np.max(jpk_image)-np.min(jpk_image))*1e-3)+'um',labelpad=-15)
    ax3d.set_zticks([np.min(jpk_image),np.max(jpk_image)],labels=[])

    ax3d.set_title('Overlay of lifetime on topography',y=0.9)
    plt.show()
    return


@app.cell(disabled=True)
def _(np, test_osc, tt_y):
    downs_i = np.linspace(0,np.shape(test_osc['Prec-5 (A)'])[0],np.shape(tt_y)[0],dtype=int,endpoint=False)
    osc_downs = np.ndarray(np.shape(tt_y))

    for idx,idx_ds in enumerate(downs_i):
        osc_downs[idx] = test_osc['Prec-5 (A)'][idx_ds]
    return (osc_downs,)


@app.cell(disabled=True)
def _(loaded_data):
    curr_flat = loaded_data['el_nice.jpk'].data['precision-5_trace'].flatten()
    el_flat = loaded_data['el_5um_3V_3.ptu'].data['Intensity'].flatten()
    return curr_flat, el_flat


@app.cell(disabled=True)
def _(curr_flat, el_flat, plt):
    plt.figure()
    plt.scatter(curr_flat,el_flat)#,c=np.arange(256**2),cmap='Blues_r')
    #plt.scatter(osc_downs,tt_y,c=downs_i,cmap='Blues',vmin=-1000)

    plt.colorbar(label='increasing time (pixel index) ->',ticks=[])
    plt.xlabel('Current')
    plt.ylabel('EL count')
    plt.show()
    return


@app.cell
def _(osc_downs, plt, tt_y):
    plt.figure()
    plt.plot(osc_downs,tt_y,'o-')
    plt.show()
    return


@app.cell(disabled=True)
def _(loaded_data, np, pd):
    #goutam stuff



    for _data in loaded_data:
        print(_data)
        _peak_dist = np.reshape(loaded_data[_data].mpm,[4194304])
        _sum_dist = np.reshape(np.sum(loaded_data[_data].cube,axis=0),[4194304])
        pd.DataFrame(_peak_dist).to_csv('C:\\Users\\MT-User\\Desktop\\export test\\'+_data+'_mpm.csv')
        pd.DataFrame(_sum_dist).to_csv('C:\\Users\\MT-User\\Desktop\\export test\\'+_data+'_sum.csv')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


if __name__ == "__main__":
    app.run()
