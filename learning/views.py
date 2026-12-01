from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from pypdf import PdfReader
from docx import Document
from .forms import LearningMaterialForm
from .models import LearningMaterial
from .models import Subject, Topic
from .forms import SubjectForm, TopicForm
from django.contrib.auth.decorators import user_passes_test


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


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def create_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = SubjectForm()

    return render(request, 'learning/subject_form.html', {
        'form': form
    })

@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def edit_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)

        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = SubjectForm(instance=subject)

    return render(request, 'learning/subject_form.html', {
        'form': form,
        'edit_mode': True
    })


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def create_topic(request):
    if request.method == 'POST':
        form = TopicForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = TopicForm()

    return render(request, 'learning/topic_form.html', {
        'form': form
    })


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def subject_list(request):
    subjects = Subject.objects.prefetch_related('topics').all()

    return render(request, 'learning/subject_list.html', {
        'subjects': subjects
    })


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def delete_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == 'POST':
        subject.delete()

    return redirect('subject_list')


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def edit_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)

    if request.method == 'POST':
        form = TopicForm(request.POST, instance=topic)

        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = TopicForm(instance=topic)

    return render(request, 'learning/topic_form.html', {
        'form': form,
        'edit_mode': True
    })


@login_required
@user_passes_test(lambda user: user.is_authenticated and user.role == 'admin')
def delete_topic(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)

    if request.method == 'POST':
        topic.delete()

    return redirect('subject_list')


@login_required
def learner_subject_list(request):
    subjects = Subject.objects.prefetch_related('topics').all()

    return render(request, 'learning/learner_subjects.html', {
        'subjects': subjects
    })