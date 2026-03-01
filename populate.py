import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fbvproject.settings')
import django
django.setup()
from testapp.models import Employee
from random import *
from faker import Faker

faker = Faker()
def populate(n):
    for i in range(n):
        fno = randint(1001,9999)
        fname = faker.name()
        fsal = randint(10000,20000)
        faddr  = faker.city()
        emp_records = Employee.objects.get_or_create(
            eno = fno,
            ename = fname,
            esal = fsal,
            eaddr = faddr
        )
n = int(input("Enter No of Employees : "))
populate(n)
print(f'{n} Records Inserted Successfully.')