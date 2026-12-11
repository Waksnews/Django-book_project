from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model=Note
        exclude=['book']
        labels={
            'reade_name':'Your Name',
            'body':'Your Note'
        }