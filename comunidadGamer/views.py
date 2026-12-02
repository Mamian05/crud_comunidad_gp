import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .forms import ComunidadForm, RegistroForm
from .models import Comunidad


def comunidad_list(request):
    query_adgp = request.GET.get("q")
    if query_adgp:
        comunidades_adgp = Comunidad.objects.filter(
            Q(nombre__icontains=query_adgp) | Q(tipo__icontains=query_adgp)
        ).order_by('-fecha_creacion')
    else:
        comunidades_adgp = Comunidad.objects.all().order_by('-fecha_creacion')
    return render(request, 'comunidadGamer/comunidad_list.html', {'comunidades': comunidades_adgp})


@login_required
def crear_comunidad(request):
    if request.method == 'POST':
        form_adgp = ComunidadForm(request.POST)
        if form_adgp.is_valid():
            form_adgp.save()
            return redirect('comunidad_list')
    else:
        form_adgp = ComunidadForm()
    return render(request, 'comunidadGamer/comunidad_form.html', {'form': form_adgp})


@login_required
def editar_comunidad(request, pk):
    comunidad_adgp = get_object_or_404(Comunidad, pk=pk)
    if request.method == 'POST':
        form_adgp = ComunidadForm(request.POST, instance=comunidad_adgp)
        if form_adgp.is_valid():
            form_adgp.save()
            return redirect('comunidad_list')
    else:
        form_adgp = ComunidadForm(instance=comunidad_adgp)
    return render(request, 'comunidadGamer/comunidad_form.html', {'form': form_adgp, 'comunidad': comunidad_adgp})


@login_required
def eliminar_comunidad(request, pk):
    comunidad_adgp = get_object_or_404(Comunidad, pk=pk)
    if request.method == 'POST':
        comunidad_adgp.delete()
        return redirect('comunidad_list')
    return render(request, 'comunidadGamer/comunidad_confirm_delete.html', {'comunidad': comunidad_adgp})


def generar_pdf_comunidades(request):
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
    except ImportError:
        return HttpResponse(
            "Falta instalar la librería reportlab. Ejecuta en tu terminal: pip install reportlab",
            status=500,
            content_type="text/plain; charset=utf-8"
        )

    response_adgp = HttpResponse(content_type='application/pdf')
    response_adgp['Content-Disposition'] = 'inline; filename="comunidades_gamer_ADGP.pdf"'
    pdf_adgp = canvas.Canvas(response_adgp, pagesize=letter)
    pdf_adgp.setTitle("Reporte de Comunidades Gamer")

    width, height = letter
    pdf_adgp.setFont("Helvetica-Bold", 16)
    pdf_adgp.drawCentredString(width / 2, height - 45, "Lista de Comunidades Gamer")

    encabezados = ["Nombre", "Tipo", "Fecha de Creación"]
    posiciones_x = [70, 260, 420]
    y = height - 85

    pdf_adgp.setFont("Helvetica-Bold", 12)
    for x, encabezado in zip(posiciones_x, encabezados):
        pdf_adgp.drawString(x, y, encabezado)

    y -= 10
    pdf_adgp.line(70, y, width - 70, y)
    y -= 20

    query_adgp = request.GET.get("q")
    if query_adgp:
        comunidades_adgp = Comunidad.objects.filter(
            Q(nombre__icontains=query_adgp) | Q(tipo__icontains=query_adgp)
        ).order_by('-fecha_creacion')
    else:
        comunidades_adgp = Comunidad.objects.all().order_by('-fecha_creacion')

    pdf_adgp.setFont("Helvetica", 11)
    for comunidad in comunidades_adgp:
        if y < 60:
            pdf_adgp.showPage()
            y = height - 50
            pdf_adgp.setFont("Helvetica", 11)

        pdf_adgp.drawString(70, y, comunidad.nombre[:28])
        pdf_adgp.drawString(260, y, comunidad.tipo[:22])
        pdf_adgp.drawString(420, y, comunidad.fecha_creacion.strftime("%d/%m/%Y %H:%M"))
        y -= 18

    fecha_generacion_adgp = datetime.date.today().strftime("%d/%m/%Y")
    pdf_adgp.setFont("Helvetica-Oblique", 10)
    pdf_adgp.drawString(70, 30, f"Fecha de generación: {fecha_generacion_adgp}")

    pdf_adgp.showPage()
    pdf_adgp.save()
    return response_adgp


def register(request):
    if request.method == 'POST':
        form_adgp = RegistroForm(request.POST)
        if form_adgp.is_valid():
            form_adgp.save()
            return redirect('login')
    else:
        form_adgp = RegistroForm()
    return render(request, 'registration/register.html', {'form': form_adgp})


def index(request):
    return render(request, 'comunidadGamer/index.html')
