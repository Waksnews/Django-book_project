from django.shortcuts import render,redirect,get_object_or_404
from .forms import NoteForm
from .models import Book
# Create your views here.

def book_list(request):
    books=Book.objects.all().order_by('-id')

    return render(request,'book_notes/book-list.html', {
        'booked':books
    })

def book_detail(request,slug):
    book=get_object_or_404(Book,slug=slug)

    if request.method=='POST':
        form=NoteForm(request.POST)
        if form.is_valid():
            note=form.save(commit=False)
            note.book=book
            note.save()
            return redirect('book-detail',slug=slug)
    else:
        form=NoteForm
        

    return render(request,'book_notes/book-detail.html',{
                'book':book,
                'form':form,
                'notes':book.notes.all().order_by('-id')
            })

def saved_books(request):
    saved_ids=request.session.get('saved_books')
    if saved_ids is None:
        saved_ids=[]

    if request.method=='POST':
        book_id=int(request.POST['book_id'])
        if book_id not in saved_ids:
            saved_ids.append(book_id)
            request.session['saved_books']=saved_ids
        return redirect('saved-books')

    books=Book.objects.filter(id__in=saved_ids)
    return render(request,'book_notes/saved-books.html',{'books':books})

    

