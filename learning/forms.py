from django import forms
from .models import LearningMaterial
from .models import Subject, Topic


class LearningMaterialForm(forms.ModelForm):

    class Meta:
        model = LearningMaterial
        fields = ['title', 'file']

    def clean_file(self):
        file = self.cleaned_data['file']

        allowed_extensions = ['.pdf', '.docx', '.txt']
        extension = '.' + file.name.split('.')[-1].lower()

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                'Only PDF, DOCX and TXT files are allowed.'
            )

        return file


class SubjectForm(forms.ModelForm):

    class Meta:
        model = Subject
        fields = ['name', 'description']


class TopicForm(forms.ModelForm):

    class Meta:
        model = Topic
        fields = ['subject', 'name', 'description']