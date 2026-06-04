from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from library.models import Book, Category, Member
from .forms import BookForm, CategoryForm, MemberForm


# ── Auth ──────────────────────────────────────────────
def admin_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        user = authenticate(request,
                            username=request.POST['username'],
                            password=request.POST['password'])
        if user and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Username/password salah atau bukan admin.')
    return render(request, 'admin_panel/login.html')


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


# ── Dashboard ─────────────────────────────────────────
@login_required(login_url='admin_login')
def dashboard(request):
    context = {
        'total_books':    Book.objects.count(),
        'total_category': Category.objects.count(),
        'total_members':  Member.objects.count(),
        'recent_books':   Book.objects.order_by('-created_at')[:5],
    }
    return render(request, 'admin_panel/dashboard.html', context)


# ── CRUD Buku ─────────────────────────────────────────
@login_required(login_url='admin_login')
def buku_list(request):
    books = Book.objects.select_related('category').all()
    return render(request, 'admin_panel/buku_list.html', {'books': books})


@login_required(login_url='admin_login')
def buku_tambah(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Buku berhasil ditambahkan!')
        return redirect('buku_list')
    return render(request, 'admin_panel/buku_form.html',
                  {'form': form, 'title': 'Tambah Buku'})


@login_required(login_url='admin_login')
def buku_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        form.save()
        messages.success(request, 'Buku berhasil diupdate!')
        return redirect('buku_list')
    return render(request, 'admin_panel/buku_form.html',
                  {'form': form, 'title': 'Edit Buku'})


@login_required(login_url='admin_login')
def buku_hapus(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Buku berhasil dihapus!')
        return redirect('buku_list')
    return render(request, 'admin_panel/confirm_hapus.html',
                  {'object': book, 'type': 'Buku'})


# ── CRUD Kategori ─────────────────────────────────────
@login_required(login_url='admin_login')
def kategori_list(request):
    categories = Category.objects.all()
    return render(request, 'admin_panel/kategori_list.html',
                  {'categories': categories})


@login_required(login_url='admin_login')
def kategori_tambah(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil ditambahkan!')
        return redirect('kategori_list')
    return render(request, 'admin_panel/kategori_form.html',
                  {'form': form, 'title': 'Tambah Kategori'})


@login_required(login_url='admin_login')
def kategori_edit(request, pk):
    cat  = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=cat)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil diupdate!')
        return redirect('kategori_list')
    return render(request, 'admin_panel/kategori_form.html',
                  {'form': form, 'title': 'Edit Kategori'})


@login_required(login_url='admin_login')
def kategori_hapus(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        cat.delete()
        messages.success(request, 'Kategori berhasil dihapus!')
        return redirect('kategori_list')
    return render(request, 'admin_panel/confirm_hapus.html',
                  {'object': cat, 'type': 'Kategori'})


# ── CRUD Member ───────────────────────────────────────
@login_required(login_url='admin_login')
def member_list(request):
    members = Member.objects.all()
    return render(request, 'admin_panel/member_list.html',
                  {'members': members})


@login_required(login_url='admin_login')
def member_tambah(request):
    form = MemberForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Member berhasil ditambahkan!')
        return redirect('member_list')
    return render(request, 'admin_panel/member_form.html',
                  {'form': form, 'title': 'Tambah Member'})


@login_required(login_url='admin_login')
def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form   = MemberForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        messages.success(request, 'Member berhasil diupdate!')
        return redirect('member_list')
    return render(request, 'admin_panel/member_form.html',
                  {'form': form, 'title': 'Edit Member'})


@login_required(login_url='admin_login')
def member_hapus(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Member berhasil dihapus!')
        return redirect('member_list')
    return render(request, 'admin_panel/confirm_hapus.html',
                  {'object': member, 'type': 'Member'})