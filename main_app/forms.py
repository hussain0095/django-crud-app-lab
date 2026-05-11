from django.forms import ModelForm
from .models import Cat, Feeding

class CatForm(ModelForm):
    class Meta:
        model = Cat
        fields = ['name', 'breed', 'description', 'age']

class FeedingForm(ModelForm):
    class Meta:
        model = Feeding
        fields = ['date', 'meal']