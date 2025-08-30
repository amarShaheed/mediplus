from django.shortcuts import render
from mediplus.models import userdetailss
from admin_app.models import doctordetails
from . models import *

# Create your views here.

def viewprofile(request):
    u_id=request.session['uid']
    data=userdetailss.objects.get(pk=u_id)
    return render(request,'userprofile.html',{'res':data})
def bookappointment(request):
    data=userdetailss.objects.all()
    return render(request,'book_appointment.html',{'res':data})
    
def bookappointment(request):
    docdata=doctordetails.objects.all()
    u_id=request.session['uid']
    if request.method == "POST":
        patientname=request.POST.get("patientname")
        patientemail=request.POST.get("patientemail")
        patientphone=request.POST.get("patientphone")
        doctorname=request.POST.get("doctorname")
        bookingdate=request.POST.get("bookingdate")
        healthproblem=request.POST.get("healthproblem")
        data=bookingdetails(userid=u_id,patientname=patientname,patientemail=patientemail,patientphone=patientphone,doctorname=doctorname,bookingdate=bookingdate,healthproblem=healthproblem)
        data.save()
    return render(request,'book_appointment.html',{'res':docdata})
