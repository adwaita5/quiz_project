from django.shortcuts import render

def home(request):
    # Initialize score as None for first page load
    score = None

    # Check if the form was submitted
    if request.method == "POST":
        score = 0  # start counting

        # Check answers
        if request.POST.get("q1") == "Delhi":
            score += 1
        if request.POST.get("q2") == "Python":
            score += 1
        if request.POST.get("q3") == "HTML":
            score += 1
        if request.POST.get("q4") == "Mercury":
            score += 1
        if request.POST.get("q5") == "Blue":
            score += 1

    # Render the home.html template with the score
    return render(request, "quiz/home.html", {"score": score})
