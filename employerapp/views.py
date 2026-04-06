from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def employerhomepage(request):
    return render(request, 'employerapp/employerhomepage.html')
def crudfunction(request):
    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {'employees': employees})

def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST['empid']
        empname = request.POST['empname']
        emploc= request.POST['emploc']
        empphone = request.POST['empphone']
        empmail = request.POST['empmail']
        print(empid)#as print is a python function it prints output in console not in browser
        print(empname)
        print(emploc)
        print(empphone)
        print(empmail)
        redirect(crudfunction)

        add=Employerdetails(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empphone=empphone,
            empmail=empmail,
        )
        add.save()
    return render(request, 'employerapp/crud.html')

def read_employee(request):
    employees = Employerdetails.objects.all()   # for dropdown
    selected_emp = None
    if request.method == "POST":
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdetails.objects.filter(empid=read_empid).first()
    context = {
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request,'employerapp/crud.html', context)
def update_employee(request):
    employees = Employerdetails.objects.all()
    update_emp = None
    update_msg = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        update_emp = Employerdetails.objects.filter(empid=empid).first()

        if "update" in request.POST and update_emp:
            update_emp.empname = request.POST.get("empname")
            update_emp.emploc = request.POST.get("emploc")
            update_emp.empphone = request.POST.get("empphone")
            update_emp.empmail = request.POST.get("empmail")
            update_emp.save()
            update_msg = "Employee updated successfully"

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "update_emp": update_emp,
        "update_msg": update_msg,
    })
def delete_employee(request):
    employees = Employerdetails.objects.all()
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "delete_msg": message
    })
