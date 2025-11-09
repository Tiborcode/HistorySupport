from django import forms

class TextUploadForm(forms.Form):
    title = forms.CharField(max_length=200, required=False, initial='AI generált teszt')
    text = forms.CharField(widget=forms.Textarea(attrs={'rows':10}), help_text='Másold be a tankönyvi szöveget ide.')
