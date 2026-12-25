from django.shortcuts import render

# Create your views here.

def show(request):
    if request.GET:
        amount = request.GET['amount']
        interest = request.GET['interest']
        period = request.GET['period']
        amount, interest, period = int(amount), int(interest), int(period)
        result = amount + amount * interest * period / 1000
        return render(request, 'index.html', {'result':result})
    return render(request, 'index.html')