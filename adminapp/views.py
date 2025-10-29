from django.shortcuts import render,redirect,get_object_or_404
from userapp.models import *
from datetime import datetime
from django.core.mail import send_mail
from FinalProject import settings


# Create your views here.

def admin_login(request):
    if request.method=='POST':
        if request.POST["username"]=="admin" and request.POST["password"]=="admin@123":
            print("Login Successfull!")
            return redirect("admin_dashboard")
        else:
            print("Error! Login Failed!...")
    return render(request,'admin_login.html')

def admin_dashboard(request):
    userdata=usersignup.objects.all()
    u=len(userdata)
    notesdata=Notes.objects.all()
    n=len(notesdata)
    return render(request,'admin_dashboard.html',{'u':u, 'n':n,'userdata':userdata})

def admin_userdata(request):
    userdata=usersignup.objects.all()
    return render(request,'admin_userdata.html',{'userdata':userdata})

def admin_notesdata(request):
    notesdata=Notes.objects.all()
    return render(request,'admin_notesdata.html',{'notesdata':notesdata})

def notes_approve(request,id):
    note=get_object_or_404(Notes,id=id)
    note.status="Approve"
    note.updated_at=datetime.now()
    note.save()
    print("Notes Approved By Admin!")
    
    #Email Sending Code
    sub="NOTES APPROVED!"
    msg=f"Dear {note.email.fullname},\n\nCongratulations!,\n\nYour notes has been APPROVED by Admin!.\nThanks & Regards\nNOTES APP TEAM\n+91 7359507546 | bhagirath.patel7546@gmail.com"
    from_id=settings.EMAIL_HOST_USER
    to_id=[note.email.email]
    
    send_mail(subject=sub,message=msg,from_email=from_id,recipient_list=to_id)
    return redirect("admin_notesdata")

def notes_reject(request,id):
    note=get_object_or_404(Notes,id=id)
    note.status="Reject"
    note.updated_at=datetime.now()
    note.save()
    print("Notes Reject By Admin!")
        
    #Email Sending Code
    sub="NOTES REJECTED!"
    msg=f"Dear {note.email.fullname},\n\nSorry!,\n\nPlease Checks Your Notes & Submit Again!,\n\nYour notes has been REJECTED by Admin!.\nThanks & Regards\nNOTES APP TEAM\n+91 7359507546 | bhagirath.patel7546@gmail.com"
    from_id=settings.EMAIL_HOST_USER
    to_id=[note.email.email]
    
    send_mail(subject=sub,message=msg,from_email=from_id,recipient_list=to_id)
    return redirect("admin_notesdata")
        
