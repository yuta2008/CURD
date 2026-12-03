from django.shortcuts import render


def cylinder_area(request):
    area = None

    if request.method == "POST":
        r = int(request.POST.get("radius"))
        h = int(request.POST.get("height"))

        area = 2 * 3.14 * r * h + 2 * 3.14 * r * r

    return render(request, "mathapp/math.html", {"area": area})