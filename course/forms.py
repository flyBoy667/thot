from django import forms

from course.models import Course


class CourseForm(forms.ModelForm):
    add_course = forms.BooleanField(widget=forms.HiddenInput, initial=True)

    class Meta:
        model = Course
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Nom du cours'}),
            'description': forms.Textarea(attrs={'placeholder': 'Description du cours'}),
        }

    def __init__(self, *args, **kwargs):
        super(CourseForm, self).__init__(*args, **kwargs)
        self.fields['professor'].empty_label = "Sélectionner un professeur"
        self.fields['sector'].empty_label = "Sélectionner  une filière"
