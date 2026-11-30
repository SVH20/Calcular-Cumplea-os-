from datetime import datetime
from django.shortcuts import render
from django.utils import timezone


def calcular_cumpleanos(request):
    """
    Vista principal que recibe el nombre y la fecha de nacimiento,
    calcula la edad exacta y determina si hoy es el cumpleaños del usuario.
    """
    contexto = {}

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        fecha_nacimiento_str = request.POST.get('fecha_nacimiento', '').strip()

        if nombre and fecha_nacimiento_str:
            try:
                fecha_nac = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
                hoy = timezone.localdate()

                if fecha_nac > hoy:
                    contexto['error'] = "La fecha de nacimiento no puede ser posterior a la fecha actual."
                else:
                    edad = hoy.year - fecha_nac.year - (
                        (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day)
                    )
                    es_cumpleanos = (hoy.month == fecha_nac.month) and (hoy.day == fecha_nac.day)

                    contexto.update({
                        'procesado': True,
                        'nombre': nombre,
                        'fecha_nacimiento': fecha_nacimiento_str,
                        'edad': edad,
                        'es_cumpleanos': es_cumpleanos,
                    })
            except ValueError:
                contexto['error'] = "El formato de fecha ingresado no es válido."
        else:
            contexto['error'] = "Debes ingresar tu nombre y fecha de nacimiento."

    return render(request, 'cumpleanos/index.html', contexto)