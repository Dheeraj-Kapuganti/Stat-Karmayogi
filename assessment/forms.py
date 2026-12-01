from django import forms
from .models import Assessment, Question


class AssessmentForm(forms.ModelForm):
    class Meta:
        model = Assessment
        fields = ['subject', 'topic', 'title']


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = [
            'question_text',
            'option_a',
            'option_b',
            'option_c',
            'option_d',
            'correct_answer'
        ]

    def clean_correct_answer(self):
        answer = self.cleaned_data['correct_answer'].upper()

        if answer not in ['A', 'B', 'C', 'D']:
            raise forms.ValidationError('Choose A, B, C or D.')

        return answer




class PDFQuestionGenerationForm(forms.Form):
    pdf_file = forms.FileField(
        widget=forms.FileInput(attrs={
            'class': 'block w-full text-sm text-slate-600 border border-slate-300 rounded-xl cursor-pointer bg-slate-50 focus:outline-none file:mr-4 file:py-3 file:px-4 file:border-0 file:bg-teal-700 file:text-white file:font-semibold hover:file:bg-teal-800'
        })
    )

    number_of_questions = forms.ChoiceField(
        choices=[
            (5, '5 Questions'),
            (10, '10 Questions'),
            (15, '15 Questions'),
            (20, '20 Questions')
        ],
        initial=10,
        widget=forms.Select(attrs={
            'class': 'w-full border border-slate-300 rounded-xl px-4 py-3 bg-white text-slate-700 focus:outline-none focus:ring-2 focus:ring-teal-500'
        })
    )

    def clean_pdf_file(self):
        file = self.cleaned_data['pdf_file']

        if not file.name.lower().endswith('.pdf'):
            raise forms.ValidationError('Only PDF files are allowed.')

        if file.size > 10 * 1024 * 1024:
            raise forms.ValidationError('Maximum PDF size is 10 MB.')

        return file
