from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Prestamo
from .forms import PrestamoForm
# from app_libro.models import Libro

# Create your views here.


def prestamo_list(request):
    prestamos = Prestamo.objects.all()
    return render(request, 'app_prestamo/prestamo_list.html', {'prestamos': prestamos})


def prestamo_create(request):
    if request.method == 'POST':
        form = PrestamoForm(request.POST)
        if form.is_valid():
            libro = form.cleaned_data['libro']
            socio = form.cleaned_data['socio']

            # Crear el préstamo (la fecha_limite se asigna automáticamente en el modelo)
            prestamo = Prestamo(
                libro=libro,
                socio=socio
            )
            prestamo.save()

            # Reducir copias disponibles
            libro.copias_disponibles -= 1
            libro.save()

            messages.success(
                request,
                f'Préstamo registrado.\n'
                f'Libro: {libro.titulo}\n'
                f'Socio: {socio.nombre_socio} {socio.apellido_socio}\n'
                f'Devolver antes del: {prestamo.fecha_limite.strftime("%d/%m/%Y %H:%M")}'
            )
            return redirect('app_prestamo:prestamo_list')
        else:
            messages.error(
                request, 'Por favor corrija los errores del formulario.')
    else:
        form = PrestamoForm()

    return render(request, 'app_prestamo/prestamo_form.html', {'form': form})


def prestamo_return(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)

    if prestamo.es_activo():
        prestamo.fecha_devolucion_real = timezone.now()
        prestamo.save()

        # Aumentar copias disponibles
        libro = prestamo.libro
        libro.copias_disponibles += 1
        libro.save()

        messages.success(
            request,
            f'Devolución registrada.\n'
            f'Libro: {libro.titulo}\n'
            f'Socio: {prestamo.socio.nombre_socio} {prestamo.socio.apellido_socio}'
        )
    else:
        messages.warning(
            request, 'Este préstamo ya fue devuelto anteriormente.')

    return redirect('app_prestamo:prestamo_list')
