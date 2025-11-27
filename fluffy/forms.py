from django.forms import ModelForm
from .models import FluffyPost

class FluffyPostForm(ModelForm):
    class Meta:
        model = FluffyPost
        fields = ['category','title','comment','image1','image2']