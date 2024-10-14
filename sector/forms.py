from django import forms

from sector.models import Sector


class SectorForm(forms.ModelForm):
    add_sector = forms.BooleanField(widget=forms.HiddenInput, initial=True)

    class Meta:
        model = Sector
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Nom de la filière'}),
            'description': forms.Textarea(attrs={'placeholder': 'Description de la filière'}),
            'amount_of_training': forms.NumberInput(attrs={'placeholder': 'Montant de la formation'})
        }
