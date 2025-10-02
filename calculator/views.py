from django.shortcuts import render
from .forms import InputForm
import math

def calculate(request):
    result = None
    error = None

    if request.method == "POST":
        form = InputForm(request.POST)
        if form.is_valid():
            a = form.cleaned_data['a']
            b = form.cleaned_data['b']
            c = form.cleaned_data['c']

            if a < 1:
                error = "Value A is too small. Must be ≥ 1."
            elif b == 0:
                    error = "Value B is 0 and will not affect the result."
            elif c < 0:
                error = "Value C cannot be negative."
            else:
                cube_c = c ** 3
                sqrt_cubed = math.sqrt(cube_c)

                if cube_c > 1000:
                    calc = sqrt_cubed * 10
                else:
                    calc = sqrt_cubed / a
                result = calc + b                

        else:
            error = "Please enter valid numeric values."
    else:
        form = InputForm()

    return render(request, "result.html", {
        "form": form,
        "result": result,
        "error": error
    })
