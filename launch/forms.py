from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    rating = forms.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Feedback
        fields = ["name", "email", "subject", "message", "rating"]
