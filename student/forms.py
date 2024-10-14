from django import forms

from student.models import Student


class StudentSectorForm(forms.ModelForm):
    student_to_sector = forms.BooleanField(widget=forms.HiddenInput, initial=True)

    students = forms.ModelMultipleChoiceField(
        queryset=Student.objects.all(),
        widget=forms.SelectMultiple,
        label="Sélectionner les étudiants"
    )

    class Meta:
        model = Student
        fields = ('sector', 'students')

    def __init__(self, *args, **kwargs):
        super(StudentSectorForm, self).__init__(*args, **kwargs)
        self.fields['sector'].empty_label = "Sélectionner  une filière"
