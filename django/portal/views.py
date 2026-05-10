from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET

STUDENT = {
    "name": "Semen Karpitsky",
    "group": "Linux Lab Batch",
    "lab_id": "Project-01",
}


@require_GET
def home(request):
    return render(
        request,
        "portal/index.html",
        {
            "student": STUDENT,
            "services": [
                "Portal page",
                "Health endpoint",
                "Reverse proxy behind nginx",
            ],
        },
    )


@require_GET
def health(request):
    return JsonResponse({"app": "django-portal", "lab": "Project-01", "status": "ok"})

