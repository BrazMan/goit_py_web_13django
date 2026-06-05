from django.db.models import Count
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import QuoteForm, AuthorForm
from .models import *
from django.core.paginator import Paginator



def main(request, page=1):
    quotes = Quote.objects.order_by('-id')
    tags = Tag.objects.annotate(num_tags=Count('quote')).order_by('-num_tags')[:10]
    per_page = 10
    paginator = Paginator(quotes, per_page)
    quotes_on_page = paginator.get_page(page)
    return render(request, 'quotes/index.html', context={'quotes': quotes_on_page, 'tags': tags})

@login_required
def upload_quote(request):
    form = QuoteForm()
    if request.method == 'POST':
        form = QuoteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(to='quotes:root')

    return render(request, 'quotes/quote_upload.html', {'form': form})

@login_required
def add_author(request):
    form = AuthorForm()
    if request.method == 'POST':
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(to='quotes:root')
    return render(request, 'quotes/add_author.html', {'form': form})

def about(request, author_id):
    author = Author.objects.get(id=author_id)

    return render(request, 'quotes/authors_page.html', {'author': author})

def filter_by_quote(request, tag):
    quotes = Quote.objects.filter(tags__tag=tag).order_by('-id')
    return render(request, 'quotes/filter_by_tag.html', {'quotes': quotes, 'tag': tag})


