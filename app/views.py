from django.shortcuts import render
from django.http import HttpResponse
from .models import Person

def index(request):
    
    Person.objects.get_or_create(name="Yaric", age=15)
    Person.objects.get_or_create(name="Vazgen", age=58)
    
    yaric = Person.objects.get(name="Yaric", age=15)
    vaz = Person.objects.get(name="Vazgen", age=58)
    vazgen = Person.objects.get(name="Vazgen")

   
    peoplebyAge = Person.objects.filter(age=15)
    for person in peoplebyAge:
        print(f"{person.name} - {person.age}")


    peoplebyAge_2 = Person.objects.exclude(age=15)
    for person in peoplebyAge_2:
        print(f"{person.name} - {person.age}")

    
    people_distinct = Person.objects.values_list("name", flat=True).distinct()

    return HttpResponse()