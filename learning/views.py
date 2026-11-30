from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from pypdf import PdfReader
from docx import Document
from .forms import LearningMaterialForm
from .models import LearningMaterial

def extract_text(material):
    extension = material.file.name.split('.')[-1].lower()

    with material.file.open('rb') as file:
        if extension == 'pdf':
            reader = PdfReader(file)
            return '\n'.join(
                page.extract_text() or '' for page in reader.pages
            )

        elif extension == 'docx':
            document = Document(file)
            return '\n'.join(
                paragraph.text for paragraph in document.paragraphs
            )

        elif extension == 'txt':
            return file.read().decode('utf-8', errors='replace')

    return ''


@login_required
def upload_material(request):
    if request.method == 'POST':
        form = LearningMaterialForm(request.POST, request.FILES)

        if form.is_valid():
            material = form.save(commit=False)
            material.user = request.user
            material.save()

            material.extracted_text = extract_text(material)
            material.save(update_fields=['extracted_text'])

            return redirect('home')
    else:
        form = LearningMaterialForm()

    return render(request, 'learning/upload.html', {'form': form})


@login_required
def material_list(request):
    materials = LearningMaterial.objects.filter(user=request.user).order_by('-uploaded_at')

    return render(request, 'learning/material_list.html', {
        'materials': materials
    })


@login_required
def delete_material(request, material_id):
    material = get_object_or_404(
        LearningMaterial,
        id=material_id,
        user=request.user
    )

    if request.method == 'POST':
        material.file.delete(save=False)
        material.delete()

    return redirect('material_list')