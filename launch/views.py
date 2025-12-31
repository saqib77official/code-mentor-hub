from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import FeedbackForm
from .models import Feedback

def launch(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thanks for your feedback! Happy New Year from Laiba Shakeel.",
            )
            return redirect("lounch")
    else:
        form = FeedbackForm()

    feedback_list = Feedback.objects.order_by("-created_at")

    return render(
        request,
        "lounch.html",
        {
            "form": form,
            "feedback_list": feedback_list,
        },
    )
