# views.py
from django.shortcuts import render, redirect
from django.http import HttpResponse
import os, csv, datetime
from django.conf import settings
from .utils import save_to_csv, convert_to_html, save_history_to_file
from django.contrib.auth.decorators import login_required
import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer



def fake_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        request.session['username'] = username
        return redirect('convert_text')  # or wherever you want to go
    return render(request, 'converter/login.html')


def convert_text_to_html(request):
    converted_html = ""
    if request.method == "POST":
        input_text = request.POST.get('input_text', '')
        converted_html = convert_to_html(input_text)
        username  = request.session.get('username', 'anonymous')
        save_to_csv(input_text, converted_html, username)
    return render(request, 'converter/index.html',{'converted_html': converted_html})


def view_history(request):
    csv_path = os.path.join(settings.BASE_DIR, 'conversion_history.csv')
    history = []

    if os.path.exists(csv_path):
        with open(csv_path, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['username'] == request.session.get('username', 'anonymous'):
                    history.append(row)

    return render(request, 'converter/history.html', {'history': history})

def download_html(request):
    if request.method == "POST":
        html_content = request.POST.get("html_content", "")
        response = HttpResponse(html_content, content_type='text/html')
        response['Content-Disposition'] = 'attachment; filename="converted.html"'
        return response


def convert_text(request):
    if request.method == 'POST':
        input_text = request.POST.get('input_text')
        output_html = convert_to_html(input_text)

        save_history_to_file(request.user, input_text, output_html)

        return render(request, 'result.html', {'output_html': output_html})
    return render(request, 'convert.html')


class BookList(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)