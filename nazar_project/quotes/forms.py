from django.contrib.admin.widgets import FilteredSelectMultiple
from django.forms import ModelForm, CharField, TextInput, ModelChoiceField, Select, ModelMultipleChoiceField, CheckboxSelectMultiple

from .models import *


class QuoteForm(ModelForm):
    tags = ModelMultipleChoiceField(queryset=Tag.objects.all(), widget=CheckboxSelectMultiple, required=True)
    author = ModelChoiceField(queryset=Author.objects.all(), widget=Select(attrs={'class': 'form-control'}), required=False)
    quote = CharField(min_length=10, widget=TextInput(attrs={'class': 'form-control'}), required=True)

    class Meta:
        model = Quote
        fields = ['tags', 'author', 'quote']


class AuthorForm(ModelForm):
    fullname = CharField(required=True, widget=TextInput(attrs={'class': 'form-control'}))
    born_date = CharField(required=True, widget=TextInput(attrs={'class': 'form-control'}))
    born_location = CharField(required=True, widget=TextInput(attrs={'class': 'form-control'}))
    description = CharField(required=True, widget=TextInput(attrs={'class': 'form-control'}))

    class Meta:
        model = Author
        fields = ['fullname', 'born_date', 'born_location', 'description']
