from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from django.http import HttpResponse, HttpRequest

def file_upload(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST' and request.FILES.get('myfile'):
        file = request.FILES['myfile']
        if file.size > 1048576:
            print('Too big file')
        else:
            fs = FileSystemStorage()
            filename = fs.save(file.name, file)
            print(f'File {filename} uploaded')
    return render(request, 'requestdataapp/file-form-upload.html')
