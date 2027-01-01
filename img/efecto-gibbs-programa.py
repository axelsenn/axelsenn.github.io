from numpy import sin, cos, pi, linspace, sum
from numpy.ma import masked_where
import matplotlib.pyplot as plt
import matplotlib.ticker as tck
import PySimpleGUI as sg
from matplotlib.widgets import Slider
from scipy.signal import sawtooth
import winsound

# Definir el layout
layout00 = [[sg.Text("Elija el tipo de señal")], [sg.Button('Diente de sierra')], [sg.Button('Triangular')]
          , [sg.Button('Salir')]]

# Crear la ventana
window00 = sg.Window('Programa para demostración del efecto de Gibbs', layout00)

while True:
    
    event, values = window00.read()

    if event == 'Diente de sierra':

        # Definir el layout
        layout0 = [[sg.Text("¿Deseas ingresar la cantidad de armónicos o el error cuadrático medio?")], [sg.Button('Armónicos')], [sg.Button('ECM')]
                , [sg.Button('Salir')]]

        # Crear la ventana
        window0 = sg.Window('Programa para demostración del efecto de Gibbs', layout0)

        # Leer los input
        while True:
            
            event, values = window0.read()

            if event == 'Armónicos':
                window0.close()

                # Define the window's contents
                layout = [[sg.Text("f(t) = π - ∑ 2/n sin(nt)")],[sg.Text("Ingrese el número de armónicos (n)")],
                        [sg.Input(key='-INPUT3-')], [sg.Text("Ingrese el rango a graficar (π.t)")],
                        [sg.Input(key='-INPUT4-')],
                        [sg.Text(size=(40,1), key='-OUTPUTw-')],
                        [sg.Text(size=(40,1), key='-OUTPUTx-')],
                        [sg.Button('Graficar'), sg.Button('Salir')]]

                # Create the window
                window = sg.Window('Programa para demostración del efecto de Gibbs', layout)

                # Display and interact with the Window using Event
                while True:
                    event, values = window.read()
                    n = int(values['-INPUT3-'])
                    L = float(values['-INPUT4-'])

                    # Definir función de aproximación
                    t = linspace(0, L*pi, 10000)
                    f = 0
                    g = 0
                    h = 0
                    j = 0
                    for i in range(1,int(n)+1):
                        f = (2/i) * sin(i*t) + f
                    f = pi - f
                    for i in range(1,11):
                        g = (2/i) * sin(i*t) + g
                    g = pi - g
                    for i in range(1,21):
                        h = (2/i) * sin(i*t) + h
                    h = pi - h
                    for i in range(1,51):
                        j = (2/i) * sin(i*t) + j
                    j = pi - j

                    ## Definir función real
                    sierra = (sawtooth(t, width=1)+1)*pi

                    # Calcular efecto de Gibbs
                    Gibbs = (max(f) - 2*pi)*2
                    Gibbs_porcentual = (Gibbs/(2*pi))*100

                    # Calcular ECM
                    ECM = (f-sierra)**2
                    ECM = (1/len(ECM))*sum(ECM)
                    ECM = round(ECM,6)

                    # Output a message to the window
                    window['-OUTPUTw-'].update("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", text_color = 'yellow')
                    window['-OUTPUTx-'].update("El error cuadrático medio es de " + str(ECM), text_color = 'yellow')

                    if event == sg.WINDOW_CLOSED or event == 'Salir':
                        break

                    if event == 'Graficar':

                        # Graficar función
                        fig, axs = plt.subplots(4, 1, sharex=True)
                        plt.subplots_adjust(bottom=0.15)
                        fig.subplots_adjust(hspace=0)
                        fig.subplots_adjust(top=0.94)
                        axs[0].xaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[0].xaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[0].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[0].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[1].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[1].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[2].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[2].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[3].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[3].yaxis.set_major_locator(tck.MultipleLocator(base=1))

                        ## g
                        upper = 2*pi
                        lower = 0
                        gupper = masked_where(g <= upper, g)
                        glower = masked_where(g >= lower, g)
                        gmiddle = masked_where((g <= lower) | (g >= upper), g)
                        o1, = axs[0].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l1, = axs[0].plot(t/pi, gmiddle/pi, color='C2', label="10 armónicos")
                        m1, = axs[0].plot(t/pi, gupper/pi, color='C3')
                        ñ1, = axs[0].plot(t/pi, glower/pi, color='C3')

                        ## h
                        upper = 2*pi
                        lower = 0
                        hupper = masked_where(h <= upper, h)
                        hlower = masked_where(h >= lower, h)
                        hmiddle = masked_where((h <= lower) | (h >= upper), h)
                        o2, = axs[1].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l2, = axs[1].plot(t/pi, hmiddle/pi, color='C4', label="20 armónicos")
                        m2, = axs[1].plot(t/pi, hupper/pi, color='C3')
                        ñ2, = axs[1].plot(t/pi, hlower/pi, color='C3')

                        ## j
                        upper = 2*pi
                        lower = 0
                        jupper = masked_where(j <= upper, j)
                        jlower = masked_where(j >= lower, j)
                        jmiddle = masked_where((j <= lower) | (j >= upper), j)
                        o3, = axs[2].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l3, = axs[2].plot(t/pi, jmiddle/pi, color='C8', label="50 armónicos")
                        m3, = axs[2].plot(t/pi, jupper/pi, color='C3')
                        ñ3, = axs[2].plot(t/pi, jlower/pi, color='C3')

                        ## f
                        upper = 2*pi
                        lower = 0
                        fupper = masked_where(f <= upper, f)
                        flower = masked_where(f >= lower, f)
                        fmiddle = masked_where((f <= lower) | (f >= upper), f)
                        o4, = axs[3].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l4, = axs[3].plot(t/pi, fmiddle/pi, color='C0', label=str(n) + " armónicos")
                        m4, = axs[3].plot(t/pi, fupper/pi, color='C3')
                        ñ4, = axs[3].plot(t/pi, flower/pi, color='C3')
                        axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                        axs[3].legend()
                        axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                        axs[2].legend()
                        axfreq = plt.axes([0.25, 0.02, 0.65, 0.03])
                        freq = Slider(axfreq, 'Armónicos (n)', 1, 100, n, valstep=1)
                        def update(val):
                            n = int(freq.val)
                            t = linspace(0, L*pi, 10000)
                            f = 0
                            for i in range(1,int(n)+1):
                                f = (2/i) * sin(i*t) + f
                            f = pi - f
                            fupper = masked_where(f <= upper, f)
                            flower = masked_where(f >= lower, f)
                            fmiddle = masked_where((f <= lower) | (f >= upper), f)
                            l4.set_ydata(fmiddle/pi)
                            m4.set_ydata(fupper/pi)
                            ñ4.set_ydata(flower/pi)
                            if n == 1:
                                l4.set_label(str(n) + " armónico")
                            else:
                                l4.set_label(str(n) + " armónicos")
                            Gibbs = (max(f) - 2*pi)*2
                            Gibbs_porcentual = (Gibbs/(2*pi))*100
                            axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                            axs[3].legend()
                            ECM = (f-sierra)**2
                            ECM = (1/len(ECM))*sum(ECM)
                            ECM = round(ECM,6)
                            axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                            axs[2].legend()

                        freq.on_changed(update)

                        axs[0].yaxis.grid(True)
                        axs[1].yaxis.grid(True)
                        axs[2].yaxis.grid(True)
                        axs[3].yaxis.grid(True)
                        axs[0].tick_params(labelsize=11)
                        axs[1].tick_params(labelsize=11)
                        axs[2].tick_params(labelsize=11)
                        axs[3].tick_params(labelsize=11)
                        axs[0].legend(prop={'size': 11})
                        axs[1].legend(prop={'size': 11})
                        axs[2].legend(prop={'size': 11})
                        axs[3].legend(prop={'size': 11})
                        fig.suptitle("Aproximación a señal diente de sierra por series de fourier", fontsize=14)
                        fig.supxlabel("t", y=0.078)
                        fig.supylabel("f(t)", x=0.06)
                        plt.show(block = False)

                # Finish up by removing from the screen
                window.close()

            if event == 'ECM':
                window0.close()

                # Define the window's contents
                layout = [[sg.Text("f(t) = π - ∑ 2/n sin(nt)")],[sg.Text("Ingrese el error cuadrático medio (ECM)")],
                        [sg.Input(key='-INPUT3-')], [sg.Text("Ingrese el rango a graficar (π.t)")],
                        [sg.Input(key='-INPUT4-')],
                        [sg.Text(size=(40,1), key='-OUTPUTw-')],
                        [sg.Text(size=(40,1), key='-OUTPUTx-')],
                        [sg.Button('Graficar'), sg.Button('Salir')]]

                # Create the window
                window = sg.Window('Programa para demostración del efecto de Gibbs', layout)

                # Display and interact with the Window using Event
                while True:
                    event, values = window.read()
                    ECM = float(values['-INPUT3-'])
                    L = float(values['-INPUT4-'])
                    t = linspace(0, L*pi, 10000)
                    g = 0
                    h = 0
                    j = 0
                    for i in range(1,11):
                        g = (2/i) * sin(i*t) + g
                    g = pi - g
                    for i in range(1,21):
                        h = (2/i) * sin(i*t) + h
                    h = pi - h
                    for i in range(1,51):
                        j = (2/i) * sin(i*t) + j
                    j = pi - j

                    if event == sg.WINDOW_CLOSED or event == 'Salir':
                        break
                    
                    if event == 'Graficar':

                        ## Definir función real
                        sierra = (sawtooth(t, width=1)+1)*pi
                        f = 0
                        for i in range(1,101):
                            f = (2/i) * sin(i*t) + f

                            ECM1 = ((pi-f)-sierra)**2
                            ECM1 = (1/len(ECM1))*sum(ECM1)
                            ECM1 = round(ECM1,6)

                            if ECM1 <= ECM:
                                n = i
                                f = pi - f

                                # Calcular efecto de Gibbs
                                Gibbs = (max(f) - 2*pi)*2
                                Gibbs_porcentual = (Gibbs/(2*pi))*100

                                # Calcular ECM
                                ECM = (f-sierra)**2
                                ECM = (1/len(ECM))*sum(ECM)
                                ECM = round(ECM,6)

                                # Output a message to the window
                                window['-OUTPUTw-'].update("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", text_color = 'yellow')
                                window['-OUTPUTx-'].update("El número de armónicos es de " + str(n), text_color = 'yellow')

                                # Graficar función
                                fig, axs = plt.subplots(4, 1, sharex=True)
                                plt.subplots_adjust(bottom=0.15)
                                fig.subplots_adjust(hspace=0)
                                fig.subplots_adjust(top=0.94)
                                axs[0].xaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[0].xaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[0].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[0].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[1].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[1].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[2].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[2].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[3].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[3].yaxis.set_major_locator(tck.MultipleLocator(base=1))

                                ## g
                                upper = 2*pi
                                lower = 0
                                gupper = masked_where(g <= upper, g)
                                glower = masked_where(g >= lower, g)
                                gmiddle = masked_where((g <= lower) | (g >= upper), g)
                                o1, = axs[0].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l1, = axs[0].plot(t/pi, gmiddle/pi, color='C2', label="10 armónicos")
                                m1, = axs[0].plot(t/pi, gupper/pi, color='C3')
                                ñ1, = axs[0].plot(t/pi, glower/pi, color='C3')

                                ## h
                                upper = 2*pi
                                lower = 0
                                hupper = masked_where(h <= upper, h)
                                hlower = masked_where(h >= lower, h)
                                hmiddle = masked_where((h <= lower) | (h >= upper), h)
                                o2, = axs[1].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l2, = axs[1].plot(t/pi, hmiddle/pi, color='C4', label="20 armónicos")
                                m2, = axs[1].plot(t/pi, hupper/pi, color='C3')
                                ñ2, = axs[1].plot(t/pi, hlower/pi, color='C3')

                                ## j
                                upper = 2*pi
                                lower = 0
                                jupper = masked_where(j <= upper, j)
                                jlower = masked_where(j >= lower, j)
                                jmiddle = masked_where((j <= lower) | (j >= upper), j)
                                o3, = axs[2].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l3, = axs[2].plot(t/pi, jmiddle/pi, color='C8', label="50 armónicos")
                                m3, = axs[2].plot(t/pi, jupper/pi, color='C3')
                                ñ3, = axs[2].plot(t/pi, jlower/pi, color='C3')

                                ## f
                                upper = 2*pi
                                lower = 0
                                fupper = masked_where(f <= upper, f)
                                flower = masked_where(f >= lower, f)
                                fmiddle = masked_where((f <= lower) | (f >= upper), f)
                                o4, = axs[3].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l4, = axs[3].plot(t/pi, fmiddle/pi, color='C0', label=str(n) + " armónicos")
                                m4, = axs[3].plot(t/pi, fupper/pi, color='C3')
                                ñ4, = axs[3].plot(t/pi, flower/pi, color='C3')
                                axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                                axs[3].legend()
                                axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                                axs[2].legend()
                                axfreq = plt.axes([0.25, 0.02, 0.65, 0.03])
                                freq = Slider(axfreq, 'Armónicos (n)', 1, 100, n, valstep=1)
                                def update(val):
                                    n = int(freq.val)
                                    t = linspace(0, L*pi, 10000)
                                    f = 0
                                    for i in range(1,int(n)+1):
                                        f = (2/i) * sin(i*t) + f
                                    f = pi - f
                                    fupper = masked_where(f <= upper, f)
                                    flower = masked_where(f >= lower, f)
                                    fmiddle = masked_where((f <= lower) | (f >= upper), f)
                                    l4.set_ydata(fmiddle/pi)
                                    m4.set_ydata(fupper/pi)
                                    ñ4.set_ydata(flower/pi)
                                    if n == 1:
                                        l4.set_label(str(n) + " armónico")
                                    else:
                                        l4.set_label(str(n) + " armónicos")
                                    Gibbs = (max(f) - 2*pi)*2
                                    Gibbs_porcentual = (Gibbs/(2*pi))*100
                                    axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                                    axs[3].legend()
                                    ECM = (f-sierra)**2
                                    ECM = (1/len(ECM))*sum(ECM)
                                    ECM = round(ECM,6)
                                    axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                                    axs[2].legend()

                                freq.on_changed(update)

                                axs[0].yaxis.grid(True)
                                axs[1].yaxis.grid(True)
                                axs[2].yaxis.grid(True)
                                axs[3].yaxis.grid(True)
                                axs[0].tick_params(labelsize=11)
                                axs[1].tick_params(labelsize=11)
                                axs[2].tick_params(labelsize=11)
                                axs[3].tick_params(labelsize=11)
                                axs[0].legend(prop={'size': 11})
                                axs[1].legend(prop={'size': 11})
                                axs[2].legend(prop={'size': 11})
                                axs[3].legend(prop={'size': 11})
                                fig.suptitle("Aproximación a señal diente de sierra por series de fourier", fontsize=14)
                                fig.supxlabel("t", y=0.078)
                                fig.supylabel("f(t)", x=0.06)
                                plt.show(block = False)
                                
                # Finish up by removing from the screen
                window.close()

            elif event == sg.WINDOW_CLOSED or event == 'Salir':
                break

        window0.close()
    
    if event == 'Triangular':

        # Definir el layout
        layout1 = [[sg.Text("¿Deseas ingresar la cantidad de armónicos o el error cuadrático medio?")], [sg.Button('Armónicos')], [sg.Button('ECM')]
                , [sg.Button('Salir')]]

        # Crear la ventana
        window1 = sg.Window('Programa para demostración del efecto de Gibbs', layout1)

        # Leer los input
        while True:
            
            event, values = window1.read()

            if event == 'Armónicos':
                window1.close()

                # Define the window's contents
                layout = [[sg.Text("f(t) = π + 4/π ∑ ((-1)^n - 1)/n^2 * cos(nt)")],[sg.Text("Ingrese el número de armónicos (n)")],
                        [sg.Input(key='-INPUT3-')], [sg.Text("Ingrese el rango a graficar (π.t)")],
                        [sg.Input(key='-INPUT4-')],
                        [sg.Text(size=(40,1), key='-OUTPUTw-')],
                        [sg.Text(size=(40,1), key='-OUTPUTx-')],
                        [sg.Button('Graficar'), sg.Button('Salir')]]

                # Create the window
                window = sg.Window('Programa para demostración del efecto de Gibbs', layout)

                # Display and interact with the Window using Event
                while True:
                    event, values = window.read()
                    n = int(values['-INPUT3-'])
                    L = float(values['-INPUT4-'])

                    # Definir función de aproximación
                    t = linspace(0, L*pi, 10000)
                    f = 0
                    g = 0
                    h = 0
                    j = 0
                    for i in range(1,int(n)+1):
                        f = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + f
                    f = pi + (4/pi) * f
                    for i in range(1,11):
                        g = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + g
                    g = pi + (4/pi) * g
                    for i in range(1,21):
                        h = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + h
                    h = pi + (4/pi) * h
                    for i in range(1,51):
                        j = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + j
                    j = pi + (4/pi) * j

                    ## Definir función real
                    sierra = (sawtooth(t, width=0.5)+1)*pi

                    # Calcular efecto de Gibbs
                    Gibbs = 0
                    Gibbs_porcentual = 0

                    # Calcular ECM
                    ECM = (f-sierra)**2
                    ECM = (1/len(ECM))*sum(ECM)
                    ECM = round(ECM,8)

                    # Output a message to the window
                    window['-OUTPUTw-'].update("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", text_color = 'yellow')
                    window['-OUTPUTx-'].update("El error cuadrático medio es de " + str(ECM), text_color = 'yellow')

                    if event == sg.WINDOW_CLOSED or event == 'Salir':
                        break

                    if event == 'Graficar':

                        # Graficar función
                        fig, axs = plt.subplots(4, 1, sharex=True)
                        plt.subplots_adjust(bottom=0.15)
                        fig.subplots_adjust(hspace=0)
                        fig.subplots_adjust(top=0.94)
                        axs[0].xaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[0].xaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[0].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[0].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[1].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[1].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[2].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[2].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                        axs[3].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                        axs[3].yaxis.set_major_locator(tck.MultipleLocator(base=1))

                        ## g
                        upper = 2*pi
                        lower = 0
                        gupper = masked_where(g <= upper, g)
                        glower = masked_where(g >= lower, g)
                        gmiddle = masked_where((g <= lower) | (g >= upper), g)
                        o1, = axs[0].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l1, = axs[0].plot(t/pi, gmiddle/pi, color='C2', label="10 armónicos")
                        m1, = axs[0].plot(t/pi, gupper/pi, color='C3')
                        ñ1, = axs[0].plot(t/pi, glower/pi, color='C3')

                        ## h
                        upper = 2*pi
                        lower = 0
                        hupper = masked_where(h <= upper, h)
                        hlower = masked_where(h >= lower, h)
                        hmiddle = masked_where((h <= lower) | (h >= upper), h)
                        o2, = axs[1].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l2, = axs[1].plot(t/pi, hmiddle/pi, color='C4', label="20 armónicos")
                        m2, = axs[1].plot(t/pi, hupper/pi, color='C3')
                        ñ2, = axs[1].plot(t/pi, hlower/pi, color='C3')

                        ## j
                        upper = 2*pi
                        lower = 0
                        jupper = masked_where(j <= upper, j)
                        jlower = masked_where(j >= lower, j)
                        jmiddle = masked_where((j <= lower) | (j >= upper), j)
                        o3, = axs[2].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l3, = axs[2].plot(t/pi, jmiddle/pi, color='C8', label="50 armónicos")
                        m3, = axs[2].plot(t/pi, jupper/pi, color='C3')
                        ñ3, = axs[2].plot(t/pi, jlower/pi, color='C3')

                        ## f
                        upper = 2*pi
                        lower = 0
                        fupper = masked_where(f <= upper, f)
                        flower = masked_where(f >= lower, f)
                        fmiddle = masked_where((f <= lower) | (f >= upper), f)
                        o4, = axs[3].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                        l4, = axs[3].plot(t/pi, fmiddle/pi, color='C0', label=str(n) + " armónicos")
                        m4, = axs[3].plot(t/pi, fupper/pi, color='C3')
                        ñ4, = axs[3].plot(t/pi, flower/pi, color='C3')
                        axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                        axs[3].legend()
                        axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                        axs[2].legend()
                        axfreq = plt.axes([0.25, 0.02, 0.65, 0.03])
                        freq = Slider(axfreq, 'Armónicos (n)', 1, 100, n, valstep=1)
                        def update(val):
                            n = int(freq.val)
                            t = linspace(0, L*pi, 10000)
                            f = 0
                            for i in range(1,int(n)+1):
                                f = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + f
                            f = pi + (4/pi) * f
                            fupper = masked_where(f <= upper, f)
                            flower = masked_where(f >= lower, f)
                            fmiddle = masked_where((f <= lower) | (f >= upper), f)
                            l4.set_ydata(fmiddle/pi)
                            m4.set_ydata(fupper/pi)
                            ñ4.set_ydata(flower/pi)
                            if n == 1:
                                l4.set_label(str(n) + " armónico")
                            else:
                                l4.set_label(str(n) + " armónicos")
                            Gibbs = 0
                            Gibbs_porcentual = 0
                            axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                            axs[3].legend()
                            ECM = (f-sierra)**2
                            ECM = (1/len(ECM))*sum(ECM)
                            ECM = round(ECM,8)
                            axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                            axs[2].legend()

                        freq.on_changed(update)

                        axs[0].yaxis.grid(True)
                        axs[1].yaxis.grid(True)
                        axs[2].yaxis.grid(True)
                        axs[3].yaxis.grid(True)
                        axs[0].tick_params(labelsize=11)
                        axs[1].tick_params(labelsize=11)
                        axs[2].tick_params(labelsize=11)
                        axs[3].tick_params(labelsize=11)
                        axs[0].legend(prop={'size': 11})
                        axs[1].legend(prop={'size': 11})
                        axs[2].legend(prop={'size': 11})
                        axs[3].legend(prop={'size': 11})
                        fig.suptitle("Aproximación a señal diente de sierra por series de fourier", fontsize=14)
                        fig.supxlabel("t", y=0.078)
                        fig.supylabel("f(t)", x=0.06)
                        plt.show(block = False)

                # Finish up by removing from the screen
                window.close()

            if event == 'ECM':
                window1.close()

                # Define the window's contents
                layout = [[sg.Text("f(t) = π + 4/π ∑ ((-1)^n - 1)/n^2 * cos(nt)")],[sg.Text("Ingrese el error cuadrático medio (ECM)")],
                        [sg.Input(key='-INPUT3-')], [sg.Text("Ingrese el rango a graficar (π.t)")],
                        [sg.Input(key='-INPUT4-')],
                        [sg.Text(size=(40,1), key='-OUTPUTw-')],
                        [sg.Text(size=(40,1), key='-OUTPUTx-')],
                        [sg.Button('Graficar'), sg.Button('Salir')]]

                # Create the window
                window = sg.Window('Programa para demostración del efecto de Gibbs', layout)

                # Display and interact with the Window using Event
                while True:
                    event, values = window.read()
                    ECM = float(values['-INPUT3-'])
                    L = float(values['-INPUT4-'])
                    t = linspace(0, L*pi, 10000)
                    g = 0
                    h = 0
                    j = 0
                    for i in range(1,11):
                        g = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + g
                    g = pi + (4/pi) * g
                    for i in range(1,21):
                        h = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + h
                    h = pi + (4/pi) * h
                    for i in range(1,51):
                        j = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + j
                    j = pi + (4/pi) * j

                    if event == sg.WINDOW_CLOSED or event == 'Salir':
                        break
                    
                    if event == 'Graficar':

                        ## Definir función real
                        sierra = (sawtooth(t, width=0.5)+1)*pi
                        f = 0
                        for i in range(1,101):
                            f = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + f

                            ECM1 = ((pi+(4/pi)*f)-sierra)**2
                            ECM1 = (1/len(ECM1))*sum(ECM1)
                            ECM1 = round(ECM1,6)

                            if ECM1 <= ECM:
                                n = i
                                f = pi + (4/pi) * f

                                # Calcular efecto de Gibbs
                                Gibbs = 0
                                Gibbs_porcentual = 0

                                # Calcular ECM
                                ECM = (f-sierra)**2
                                ECM = (1/len(ECM))*sum(ECM)
                                ECM = round(ECM,8)

                                # Output a message to the window
                                window['-OUTPUTw-'].update("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", text_color = 'yellow')
                                window['-OUTPUTx-'].update("El número de armónicos es de " + str(n), text_color = 'yellow')

                                # Graficar función
                                fig, axs = plt.subplots(4, 1, sharex=True)
                                plt.subplots_adjust(bottom=0.15)
                                fig.subplots_adjust(hspace=0)
                                fig.subplots_adjust(top=0.94)
                                axs[0].xaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[0].xaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[0].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[0].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[1].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[1].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[2].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[2].yaxis.set_major_locator(tck.MultipleLocator(base=1))
                                axs[3].yaxis.set_major_formatter(tck.FormatStrFormatter('%g $\pi$'))
                                axs[3].yaxis.set_major_locator(tck.MultipleLocator(base=1))

                                ## g
                                upper = 2*pi
                                lower = 0
                                gupper = masked_where(g <= upper, g)
                                glower = masked_where(g >= lower, g)
                                gmiddle = masked_where((g <= lower) | (g >= upper), g)
                                o1, = axs[0].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l1, = axs[0].plot(t/pi, gmiddle/pi, color='C2', label="10 armónicos")
                                m1, = axs[0].plot(t/pi, gupper/pi, color='C3')
                                ñ1, = axs[0].plot(t/pi, glower/pi, color='C3')

                                ## h
                                upper = 2*pi
                                lower = 0
                                hupper = masked_where(h <= upper, h)
                                hlower = masked_where(h >= lower, h)
                                hmiddle = masked_where((h <= lower) | (h >= upper), h)
                                o2, = axs[1].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l2, = axs[1].plot(t/pi, hmiddle/pi, color='C4', label="20 armónicos")
                                m2, = axs[1].plot(t/pi, hupper/pi, color='C3')
                                ñ2, = axs[1].plot(t/pi, hlower/pi, color='C3')

                                ## j
                                upper = 2*pi
                                lower = 0
                                jupper = masked_where(j <= upper, j)
                                jlower = masked_where(j >= lower, j)
                                jmiddle = masked_where((j <= lower) | (j >= upper), j)
                                o3, = axs[2].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l3, = axs[2].plot(t/pi, jmiddle/pi, color='C8', label="50 armónicos")
                                m3, = axs[2].plot(t/pi, jupper/pi, color='C3')
                                ñ3, = axs[2].plot(t/pi, jlower/pi, color='C3')

                                ## f
                                upper = 2*pi
                                lower = 0
                                fupper = masked_where(f <= upper, f)
                                flower = masked_where(f >= lower, f)
                                fmiddle = masked_where((f <= lower) | (f >= upper), f)
                                o4, = axs[3].plot(t/pi, sierra/pi, color='C7', label="Diente de sierra")
                                l4, = axs[3].plot(t/pi, fmiddle/pi, color='C0', label=str(n) + " armónicos")
                                m4, = axs[3].plot(t/pi, fupper/pi, color='C3')
                                ñ4, = axs[3].plot(t/pi, flower/pi, color='C3')
                                axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                                axs[3].legend()
                                axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                                axs[2].legend()
                                axfreq = plt.axes([0.25, 0.02, 0.65, 0.03])
                                freq = Slider(axfreq, 'Armónicos (n)', 1, 100, n, valstep=1)
                                def update(val):
                                    n = int(freq.val)
                                    t = linspace(0, L*pi, 10000)
                                    f = 0
                                    for i in range(1,int(n)+1):
                                        f = ((((-1)**i)-1)/(i**2)) * cos((i*t)) + f
                                    f = pi + (4/pi) * f
                                    fupper = masked_where(f <= upper, f)
                                    flower = masked_where(f >= lower, f)
                                    fmiddle = masked_where((f <= lower) | (f >= upper), f)
                                    l4.set_ydata(fmiddle/pi)
                                    m4.set_ydata(fupper/pi)
                                    ñ4.set_ydata(flower/pi)
                                    if n == 1:
                                        l4.set_label(str(n) + " armónico")
                                    else:
                                        l4.set_label(str(n) + " armónicos")
                                    Gibbs = 0
                                    Gibbs_porcentual = 0
                                    axs[3].set_title("El efecto de Gibbs es de " + str(round(Gibbs_porcentual,2)) + "%", loc='right', y=-0.35, fontsize=11, color='C3')
                                    axs[3].legend()
                                    ECM = (f-sierra)**2
                                    ECM = (1/len(ECM))*sum(ECM)
                                    ECM = round(ECM,8)
                                    axs[2].set_title("El error cuadrático medio es de " + str(ECM), loc='right', y=-1.5, fontsize=11, color='C1')
                                    axs[2].legend()

                                freq.on_changed(update)

                                axs[0].yaxis.grid(True)
                                axs[1].yaxis.grid(True)
                                axs[2].yaxis.grid(True)
                                axs[3].yaxis.grid(True)
                                axs[0].tick_params(labelsize=11)
                                axs[1].tick_params(labelsize=11)
                                axs[2].tick_params(labelsize=11)
                                axs[3].tick_params(labelsize=11)
                                axs[0].legend(prop={'size': 11})
                                axs[1].legend(prop={'size': 11})
                                axs[2].legend(prop={'size': 11})
                                axs[3].legend(prop={'size': 11})
                                fig.suptitle("Aproximación a señal diente de sierra por series de fourier", fontsize=14)
                                fig.supxlabel("t", y=0.078)
                                fig.supylabel("f(t)", x=0.06)
                                plt.show(block = False)
                                
                # Finish up by removing from the screen
                window.close()

            elif event == sg.WINDOW_CLOSED or event == 'Salir':
                break
        window1.close()

    elif event == sg.WINDOW_CLOSED or event == 'Salir':
        break
    
window00.close()


            