from django.urls import path
from . import views


app_name = 'quotes'

urlpatterns = [
    path('', views.main, name='root'),
    path('<int:page>', views.main, name='root_paginate'),
    path('quote_upload', views.upload_quote, name='quote_upload'),
    path('add_author', views.add_author, name='add_author'),
    path('authors_page/<int:author_id>', views.about, name='author_page'),
    path('filter/<str:tag>', views.filter_by_quote, name='filter_by_quote'),
    # path('top_ten_tags', views.top_ten_tags, name='top_tags'),
]
