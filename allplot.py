import marimo

__generated_with = "0.24.0"
app = marimo.App(width="columns", layout_file="layouts/allplot.grid.json")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    **THE ALLPLOT**

    -----------------------

    PQ = Picoquant related stuff i.e. TR-PL

    HS = Photonetc. hyperspectral data with related stuff (images,videos etc.) to be implemented

    JPK = JPK AFM stuff, basic formats for now with QI mode to be implemented

    -----------------------

    For now assumes JPK data was collected from a scanning region centered on the optics
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    **Load data**

    PQ takes .ptu or .pqres files

    HS takes .h5 files

    JPK takes .jpk, .jpk-qi-image or .gwy files
    """)
    return


@app.cell(hide_code=True)
def _(connect_error_callout, mo, reload_connection_error_list):
    reload_connection_error_list
    mo.hstack(connect_error_callout,justify='start')
    return


@app.cell(hide_code=True)
def _(dir_refresh):
    dir_refresh
    return


@app.cell(hide_code=True)
def _(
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
    mo.vstack(
        [
         mo.md('''
         Fast file browser
         \n --------------------
         '''),
         mo.hstack([pq_ws_dropdown,pq_file_dropdown,pq_load],justify='start',align='stretch'),
         mo.hstack([hs_usr_dropdown,hs_ws_dropdown,hs_file_dropdown,hs_load],justify='start',align='stretch'),
         mo.hstack([jpk_ws_dropdown,jpk_file_dropdown,jpk_load],justify='start',align='stretch')
        ],gap=1,heights='equal'
    )
    return


@app.cell(hide_code=True)
def _(browser_load_button, browser_path, mo):
    mo.vstack([
        mo.md('''
        Free file browser
        \n ----------------
        '''),
        mo.hstack([browser_path,mo.md('   ||   '),browser_load_button],justify='start')
    ])
    return


@app.cell(hide_code=True)
def _(free_filebrowser):
    free_filebrowser
    return


@app.cell(hide_code=True)
def _(clear_data_button, loaded_data_table, mo):
    mo.vstack([loaded_data_table,clear_data_button])
    return


@app.cell(hide_code=True)
def _(iaf_ax, mo):
    mo.accordion(
        {'Show data collection areas':mo.ui.matplotlib(axes=iaf_ax)}
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ---------------

    **Processing**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Add processed afm channel
    """)
    return


@app.cell(hide_code=True)
def _(
    afm_proccess_channel_dd,
    afm_proccess_dd,
    afm_process_button,
    mo,
    switch_align,
    switch_floor,
    switch_level,
):
    mo.hstack([mo.hstack([afm_proccess_dd,afm_proccess_channel_dd],justify='start'),switch_level,switch_align,switch_floor,afm_process_button])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    Add guassian filtered channel
    """)
    return


@app.cell(hide_code=True)
def _(
    gaus_filt_button,
    gaus_filt_channel_dd,
    gaus_filt_dd,
    gaus_filt_sigma_input,
    mo,
):
    mo.hstack([mo.hstack([gaus_filt_dd,gaus_filt_channel_dd],justify='start'),gaus_filt_sigma_input,gaus_filt_button])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ---------------

    **Plotting**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    num_plots = mo.ui.number(label='Number of images',start=1,step=1)
    num_plots
    return (num_plots,)


@app.cell(hide_code=True)
def _(mo):
    mo.hstack([mo.hstack([mo.md('Select loaded data'),mo.md('Select Channel')],justify='start',gap=2),mo.hstack([mo.md('Select colormaps'),mo.md('Colorbar labels'),mo.md('Plot titles'),mo.md('Scalebar sizes (um)'),mo.md('Colorbar min and max')],justify='end',gap=2)])
    return


@app.cell(hide_code=True)
def _(
    mo,
    plot_cbarlabel_list,
    plot_cbarlims_max,
    plot_cbarlims_min,
    plot_channel_list,
    plot_cmap_list,
    plot_list,
    plot_scalebar_list,
    plot_title_list,
):
    mo.hstack([mo.hstack([mo.vstack(plot_list),mo.vstack(plot_channel_list)],justify='start'),mo.hstack([mo.vstack(plot_cmap_list),mo.vstack(plot_cbarlabel_list),mo.vstack(plot_title_list),mo.vstack(plot_scalebar_list),mo.vstack(plot_cbarlims_min),mo.vstack(plot_cbarlims_max)],justify='start')],justify='start',align='stretch')
    return


@app.cell(hide_code=True)
def _(mo):
    same_area_switch = mo.ui.switch(label='Crop to same area')
    same_area_switch
    return (same_area_switch,)


@app.cell(hide_code=True)
def _(mo):
    plot_button = mo.ui.run_button(label='Plot')
    plot_button
    return (plot_button,)


@app.cell
def _(plot_fig):
    plot_fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    ---------------

     The code

     ------------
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
        asyncio,
        gwy,
        h5py,
        hs_filepath,
        jpk_filepath,
        load_jpk,
        loaded_data,
        mo,
        np,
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
    pq_ws_dropdown = mo.ui.dropdown(options=pq_ws_list,label='PQ Workspace',searchable=True)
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
    pq_file_dropdown = mo.ui.dropdown(options=pq_file_list,label='PQ File',searchable=True)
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
    hs_usr_dropdown = mo.ui.dropdown(options=hs_usr_list,label='HS User',searchable=True)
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
    hs_ws_dropdown = mo.ui.dropdown(options=hs_ws_list,label='HS Workspace',searchable=True)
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
    hs_file_dropdown = mo.ui.dropdown(options=hs_file_list,label='HS File',searchable=True)
    return (hs_file_dropdown,)


@app.cell
def _(hs_filepath, mo):
    hs_file_browser_new = mo.ui.file_browser(label='select HS file',initial_path=hs_filepath)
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
    loaded_data,
    mo,
    set_table_refresh,
):
    mo.stop(not browser_load_button.value)

    for _file in free_filebrowser.value:

        _filename = _file.name
        _filepath = _file.path

        if file_ext(_filename) == 'h5':
            loaded_data[_filename] = load_hs_file(_filepath)

        if file_ext(_filename) == 'ptu':
            loaded_data[_filename] = load_ptu_file(_filepath)

        if file_ext(_filename) == 'pqres':
            loaded_data[_filename] = load_pqres_file(_filepath)

        if file_ext(_filename) == 'jpk' or 'jpk-qi-image':
            loaded_data[_filename] = load_jpk_file(_filepath)

        if file_ext(_filename) == 'gwy':
            loaded_data[_filename] = load_gwy_file(_filepath)

    set_table_refresh(True)
    return


@app.cell
def _(browser_path, dir_refresh, mo):
    if dir_refresh == True:
        pass

    free_filebrowser = mo.ui.file_browser(initial_path=browser_path.value,label='choose files')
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
def _(loaded_data, mo, table_refresh):
    # building a table of data names and types on refresh
    table_refresh
    loaded_data_ui_list = []

    for _data in loaded_data:
        loaded_data_ui_list.append({'File Name':_data,'Data Type':type(loaded_data[_data]).__name__})

    loaded_data_table = mo.ui.table(data=loaded_data_ui_list,label='Loaded Data')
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
def _(loaded_data, mo, np, plt, table_refresh):
    # visualisiation of the imaging area for each measurement
    table_refresh
    def create_box(coords,**kwargs):
        """outputs a matplot rectangle patch based on measurement coordinates"""
        box_size = [np.max(coords[0])-np.min(coords[0]),np.max(coords[1])-np.min(coords[1])]
        box = (0-box_size[0]/2,0-box_size[1]/2,box_size[0],box_size[1])
        return plt.Rectangle((box[0],box[1]),box[2],box[3],**kwargs)


    imaging_area_fig, iaf_ax = plt.subplots()
    iaf_size = 1000 #um
    iaf_ax.set_aspect(1)
    iaf_ax.set_xlim(-iaf_size/2,iaf_size/2)
    iaf_ax.set_ylim(-iaf_size/2,iaf_size/2)
    iaf_ax.set_xlabel('X (um)')
    iaf_ax.set_ylabel('Y (um)')
    for iaf_dname in loaded_data.keys():
        if type(loaded_data[iaf_dname]).__name__ == 'jpk_data':
            jpk_box = create_box(loaded_data[iaf_dname].coords,fill=False,ec='C0',ls='--',label='jpk image area: '+iaf_dname)
            iaf_ax.add_patch(jpk_box)
        elif type(loaded_data[iaf_dname]).__name__ == 'pq_data':
            pq_box = create_box(loaded_data[iaf_dname].coords,fill=False,ec='C2',ls='--',label='pq image area: '+iaf_dname)
            iaf_ax.add_patch(pq_box)
        elif type(loaded_data[iaf_dname]).__name__ == 'hs_data':
            hs_box = create_box(loaded_data[iaf_dname].coords,fill=False,ec='C1',ls='--',label='hs image area: '+iaf_dname)
            iaf_ax.add_patch(hs_box)
    iaf_ax.legend()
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
def _(loaded_data, mo, table_refresh):
    table_refresh
    afm_proccess_dd = mo.ui.dropdown(loaded_data.keys())
    return (afm_proccess_dd,)


@app.cell
def _(afm_proccess_dd, loaded_data, mo):
    if afm_proccess_dd.value is not None:
        afm_proccess_channel_dd = mo.ui.dropdown(loaded_data[afm_proccess_dd.value].channels)

    else:
        afm_proccess_channel_dd = mo.ui.dropdown([])
    return (afm_proccess_channel_dd,)


@app.cell
def _(mo):
    afm_process_button = mo.ui.run_button(label='Add')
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
    return


@app.cell
def _(loaded_data, mo, table_refresh):
    #gaussian filter
    table_refresh
    gaus_filt_dd = mo.ui.dropdown(loaded_data.keys())
    return (gaus_filt_dd,)


@app.cell
def _(gaus_filt_dd, loaded_data, mo):
    if gaus_filt_dd.value is not None:
        gaus_filt_channel_dd = mo.ui.dropdown(loaded_data[gaus_filt_dd.value].channels)

    else:
        gaus_filt_channel_dd = mo.ui.dropdown([])
    return (gaus_filt_channel_dd,)


@app.cell
def _(mo):
    gaus_filt_button = mo.ui.run_button(label='Add')
    gaus_filt_sigma_input = mo.ui.number(label='Sigma',value=2,step=1)
    return gaus_filt_button, gaus_filt_sigma_input


@app.cell
def _(
    gaus_filt_button,
    gaus_filt_channel_dd,
    gaus_filt_dd,
    gaus_filt_sigma_input,
    loaded_data,
    mo,
    np,
    sp,
):
    # guassian smoothing
    mo.stop(not gaus_filt_button.value)


    im_gaus_filt_raw = np.array(loaded_data[gaus_filt_dd.value].data[gaus_filt_channel_dd.value])

    im_gaus_filter = sp.ndimage.gaussian_filter(im_gaus_filt_raw, sigma=gaus_filt_sigma_input.value)

    loaded_data[gaus_filt_dd.value].add_data(gaus_filt_channel_dd.value + '_gaussian_filtered',im_gaus_filter)
    loaded_data[gaus_filt_dd.value].add_channel(gaus_filt_channel_dd.value + '_gaussian_filtered')
    return


@app.cell
def _():
    # Plotting data section
    return


@app.cell
def _(loaded_data, mo, num_plots, table_refresh):
    table_refresh

    plot_list = mo.ui.array([mo.ui.dropdown(loaded_data.keys())]*num_plots.value)
    return (plot_list,)


@app.cell
def _(loaded_data, mo, num_plots, plot_list):
    # updating channel select based on data type

    plot_channel_list = ['']*num_plots.value # maybe someday move this so that it doesnt clear the list everytime
    for index, plot_file in enumerate(plot_list):

        if plot_file.value == None:
            break

        if type(loaded_data[plot_file.value]).__name__ == 'jpk_data':
            plot_channel_list[index] = mo.ui.dropdown(loaded_data[plot_file.value].channels)

        if type(loaded_data[plot_file.value]).__name__ == 'pq_data':
            plot_channel_list[index] = mo.ui.dropdown(loaded_data[plot_file.value].data.keys())

        if type(loaded_data[plot_file.value]).__name__ == 'hs_data':
            plot_channel_list[index] = [mo.ui.dropdown(['Peak position','Wavelength']),mo.ui.number(start=400,stop=1000,step=2)]
    return (plot_channel_list,)


@app.cell
def _(mo, num_plots):
    colormap_list = ['viridis', 'plasma', 'inferno', 'magma','afmhot','Spectral_r', 'coolwarm','gray','cool','winter']
    plot_cmap_list = mo.ui.array([mo.ui.dropdown(colormap_list,allow_select_none=False,value='viridis')]*num_plots.value)
    plot_cbarlabel_list = mo.ui.array([mo.ui.text(placeholder='cbar label')]*num_plots.value)
    plot_title_list = mo.ui.array([mo.ui.text(placeholder='title')]*num_plots.value)
    plot_scalebar_list = mo.ui.array([mo.ui.number(value=0)]*num_plots.value)
    plot_cbarlims_min = mo.ui.array([mo.ui.text()]*num_plots.value)
    plot_cbarlims_max = mo.ui.array([mo.ui.text()]*num_plots.value)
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
    grid_plot,
    loaded_data,
    mo,
    np,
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
            if plot_channel_list[_idx][0].value == 'Peak position':
                _plot_data[_idx] = loaded_data[_plot_file.value].mpm
            else:
                _wvl_idx = np.argwhere(loaded_data[_plot_file.value].wvls==plot_channel_list[_idx][1].value)
                _plot_data[_idx] = np.flipud(loaded_data[_plot_file.value].data[_wvl_idx,:,:][0][0])
        else:
            _plot_data[_idx] = loaded_data[_plot_file.value].data[plot_channel_list[_idx].value]
            _plot_coords[_idx] = loaded_data[_plot_file.value].coords

    plot_fig = grid_plot(_plot_data,_plot_coords,cmaps=_plot_colormaps,colobarlabels=_plot_cbarlabels,titles=_plot_titles,scalebar_sizes=_plot_scalebar_sizes,same_area=same_area_switch.value,cbar_limits=_plot_clims)
    return (plot_fig,)


@app.function
def lim_float(lims):
    new_lims = []
    for lim in lims:
        if lim == '':
            new_lims.append(None)
        else:
            new_lims.append(float(lim))
    return new_lims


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
                cbar_limits.append((np.min(data_i),np.max(data_i)))
        if same_area == True:
            [xlims,ylims] = same_area_function(coords)

        fig, empty_ax = plt.subplots(figsize=figsize,layout='constrained')
        fig.clear()

        for i in range(num_images):
            X,Y = np.meshgrid(coords[i][1],coords[i][0])
            ax = fig.add_subplot(nrows,ncols,i+1,aspect=1)
            im = ax.pcolormesh(X,Y,data[i],cmap=cmaps[i],vmin=cbar_limits[i][0],vmax=cbar_limits[i][1],shading='auto')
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


        pq_x = pq_data_temp.coords['X']*1e6
        pq_y = pq_data_temp.coords['Y']*1e6

        pq_intensity_ud = np.flipud(pq_intensity)
        pq_lifetime_ud = np.flipud(pq_lifetime)

        return pq_data(pq_intensity_ud,pq_lifetime_ud*1e9,[pq_x,pq_y])

    return (load_ptu_file,)


@app.cell
def _(np, ptu):
    def load_pqres_file(file):
        """loads pqres file int and lifetime, and flips ud"""
        pq_data_temp = ptu.PqFile(file)
        pq_data_array = pq_data_temp.tags
        nx = pq_data_array['VarAnaFLTPixX']
        ny = pq_data_array['VarAnaFLTPixY']
        pq_lt_temp = np.array(pq_data_array['VarAnaFLTData'])
        pq_int_temp = np.array(pq_data_array['VarAnaIntData'])

        if np.shape(pq_lt_temp)[0] < nx*ny:
            # if the data has missing elements shorter than the resolution squared im adding 0s
            pq_zeros = np.zeros(nx*ny-np.shape(pq_lt_temp)[0])
            pq_lifetime = np.append(pq_lt_temp,pq_zeros).reshape(nx,ny)*1e9 #ns
            pq_intensity = np.append(pq_int_temp,pq_zeros).reshape(nx,ny)

        else:
            pq_lifetime = pq_lt_temp.reshape(nx,ny)*1e9 #ns
            pq_intensity = pq_int_temp.reshape(nx,ny)

        # building x and y coords
        pq_x = np.arange(0,nx*pq_data_array['VarImageResolution'],pq_data_array['VarImageResolution'])
        pq_y = np.arange(0,ny*pq_data_array['VarImageResolution'],pq_data_array['VarImageResolution'])

        pq_intensity_ud = np.flipud(pq_intensity)
        pq_lifetime_ud = np.flipud(pq_lifetime)

        return pq_data(pq_intensity_ud,pq_lifetime_ud,[pq_x,pq_y])


    return (load_pqres_file,)


@app.cell
def _(np, pq_filepath, ptu):
    pq_data_temp = ptu.PqFile(pq_filepath+'260826_lukas_EL.sptw\\'+'EL_test_6_OFLIM.pqres')
    pq_data_array = pq_data_temp.tags
    nx = pq_data_array['VarAnaFLTPixX']
    ny = pq_data_array['VarAnaFLTPixY']
    pq_lt_temp = np.array(pq_data_array['VarAnaFLTData'])
    pq_int_temp = np.array(pq_data_array['VarAnaIntData'])
    pq_zeros = np.zeros(nx*ny-np.shape(pq_lt_temp)[0])
    pq_lifetime = np.append(pq_lt_temp,pq_zeros).reshape(nx,ny)*1e9 #ns
    pq_intensity = np.append(pq_int_temp,pq_zeros).reshape(nx,ny)
    return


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

        return np.reshape(peak_pos_array,[len_x,len_y])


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
    loaded_data,
    set_table_refresh,
):
    # loading jpk data button

    if jpk_load.value == True:
        jpk_workspace = jpk_ws_dropdown.value+'/'
        jpk_filename = jpk_file_dropdown.value

        if file_ext(jpk_filename) == 'jpk' or 'jpk-qi-image':
            loaded_data[jpk_filename] = load_jpk_file(jpk_filepath+jpk_workspace+jpk_filename)

        if file_ext(jpk_filename) == 'gwy':
            loaded_data[jpk_filename] = load_gwy_file(jpk_filepath+jpk_workspace+jpk_filename)

        set_table_refresh(True)
    return


@app.cell
def _(jpk_channels, load_jpk, np):
    #loading .jpk data function
    # to do: add offsets from jpk metadata incase the image wasnt centered

    def load_jpk_file(file):

        jpk_channel_list = jpk_channels(file)
        jpk_im_temp, jpk_res = load_jpk(file, channel=jpk_channel_list[0])
        jpk_res = jpk_res*1e-3 #um
        jpk_x = np.arange(0,np.shape(jpk_im_temp)[0]*jpk_res,jpk_res)
        jpk_y = np.arange(0,np.shape(jpk_im_temp)[1]*jpk_res,jpk_res)

        jpk_data_temp = jpk_data(channels=jpk_channel_list,coords=[jpk_x,jpk_y])

        for channel in jpk_channel_list:
            jpk_im, jpk_res = load_jpk(file, channel=channel)
            jpk_data_temp.add_data(channel,jpk_im)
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
class pq_data:
    def __init__(self,int_im,lt_im,coords):
        self.data = {'Intensity':int_im,'Fast Lifetime':lt_im}
        self.coords = coords

    def add_data(self,channel,im):
        self.data[channel] = im


@app.cell
def _(hs_peak_position_basic):
    class hs_data:
        def __init__(self,cube,coords,wvls):
            self.data = cube
            self.coords = coords
            self.wvls = wvls
            self.mpm = hs_peak_position_basic(cube,wvls)

    return (hs_data,)


@app.cell
def _(loaded_data, mo):
    # difference image
    mo.stop(True)

    diff_im = loaded_data['s2,3_exmap_4V_1.ptu'].data["Fast Lifetime"] - loaded_data["s2,3_exmap_0V_2.ptu"].data["Fast Lifetime"]

    loaded_data["s2,3_exmap_4V_1.ptu"].add_data(channel="diff_0V",im=diff_im)
    return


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


@app.cell
def _(np, plt, pq_filepath, ptu):
    #plotting trpl curves

    #mo.stop(True)

    trpl_file_1 = pq_filepath+'261014_lukas_bias_trpl.sptw\\'+'s2,2_afm_-2V_og_spot_1_OTCSPC.pqres'
    trpl_file_2 = pq_filepath+'261014_lukas_bias_trpl.sptw\\'+'s2,2_afm_-2V+50mA_light1_OTCSPC.pqres'
    trpl_file_3 = pq_filepath+'261014_lukas_bias_trpl.sptw\\'+'s2,2_afm_2V+50mA_light_bias_1_OTCSPC.pqres'
    trpl_file_4 = pq_filepath+'261014_lukas_bias_trpl.sptw\\'+'s2,2_afm_2V_bais_1_OTCSPC.pqres'

    trpl_curve_1 = ptu.PqFile(trpl_file_1).tags
    trpl_curve_1_x = trpl_curve_1['VarOverallDecayX']
    trpl_curve_1_y = trpl_curve_1['VarOverallDecayY']

    trpl_curve_2 = ptu.PqFile(trpl_file_2).tags
    trpl_curve_2_x = trpl_curve_2['VarOverallDecayX']
    trpl_curve_2_y = trpl_curve_2['VarOverallDecayY']

    trpl_curve_3 = ptu.PqFile(trpl_file_3).tags
    trpl_curve_3_x = trpl_curve_3['VarOverallDecayX']
    trpl_curve_3_y = trpl_curve_3['VarOverallDecayY']

    trpl_curve_4 = ptu.PqFile(trpl_file_4).tags
    trpl_curve_4_x = trpl_curve_4['VarOverallDecayX']
    trpl_curve_4_y = trpl_curve_4['VarOverallDecayY']


    #trpl_fit_1 = ptu.PqFile(pq_filepath+'260922_lukas_el.sptw\\'+'TCSPC_Fitting_1.pqres').tags
    #trpl_fit_1_x = trpl_fit_1['VarTF_0_V55X']
    #trpl_fit_1_y = trpl_fit_1['VarTF_0_V55Y']

    #trpl_fit_2 = ptu.PqFile(pq_filepath+'260922_lukas_el.sptw\\'+'TCSPC_Fitting_2.pqres').tags
    #trpl_fit_2_x = trpl_fit_2['VarTF_0_V55X']
    #trpl_fit_2_y = trpl_fit_2['VarTF_0_V55Y']

    #trpl_fit_3 = ptu.PqFile(pq_filepath+'260922_lukas_el.sptw\\'+'TCSPC_Fitting_3.pqres').tags
    #trpl_fit_3_x = trpl_fit_3['VarTF_0_V55X']
    #trpl_fit_3_y = trpl_fit_3['VarTF_0_V55Y']


    xticks = np.arange(0,130,10)

    plt.figure()

    plt.semilogy(trpl_curve_1_x,trpl_curve_1_y,color='C0',alpha=1,linewidth=1,label='-volt')
    plt.semilogy(trpl_curve_2_x,trpl_curve_2_y,color='C1',alpha=1,linewidth=1,label='-volt+light')
    #plt.semilogy(trpl_curve_4_x,trpl_curve_4_y,color='C2',alpha=1,linewidth=1,label='volt')
    #plt.semilogy(trpl_curve_3_x,trpl_curve_3_y,color='C3',alpha=1,linewidth=1,label='light + volt')


    #plt.semilogy(trpl_fit_1_x,trpl_fit_1_y,color='r',linewidth=1.5,label='0V Bias \n'+r'$\tau_1$ = 20ns'+'\n'+r'$\tau_2$ = 5ns')
    #plt.semilogy(trpl_fit_2_x,trpl_fit_2_y,color='b',linewidth=1.5,label='+3V Bias \n'+r'$\tau_1$ = 25ns'+'\n'+r'$\tau_2$ = 5ns')
    #plt.semilogy(trpl_fit_3_x,trpl_fit_3_y,color='g',linewidth=1.5,label='-3V Bias \n'+r'$\tau_1$ = 25ns'+'\n'+r'$\tau_2$ = 5ns')

    plt.legend()#ncols=3)
    plt.xlabel('Time (ns)')
    plt.xlim([0,120e-9])
    plt.ylim([1e3,5e6])
    plt.xticks(xticks*1e-9,labels=xticks)
    plt.ylabel('Counts')
    plt.show()
    return


if __name__ == "__main__":
    app.run()
