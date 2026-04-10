from django import forms
from .views import Employe


class EmployeForm (forms.ModelForm) :
    class Meta :
        model = Employe
        fields = ['nom', 'email', 'post', 'salaire']
        widgets = {
            'nom' : forms.TextInput(attrs={
                'class' : 'input w-full',
                'placeholder' : 'Entrer votre Nom'
            }),
            'email' : forms.TextInput(attrs={
                'class' : 'input w-full',
                'placeholder' : 'Entrer votre Email'
            }),
            'post' : forms.TextInput(attrs={
                'class' : 'input w-full',
                'placeholder' : 'Entrer votre Post'
            }),
            'salaire' : forms.TextInput(attrs={
                'class' : 'input w-full',
                'placeholder' : 'Entrer votre Post'
            }),
        }